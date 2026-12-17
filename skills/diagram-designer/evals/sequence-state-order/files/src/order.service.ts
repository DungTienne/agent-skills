import { Injectable, BadRequestException } from '@nestjs/common';
import { Cron } from '@nestjs/schedule';
import { OrderRepository } from './order.repository';
import { PaymentGateway, PaymentDeclinedError } from './payment.gateway';
import { MessageQueue } from './message.queue';
import { OrderStatus } from './order.status';

@Injectable()
export class OrderService {
  constructor(
    private readonly repo: OrderRepository,
    private readonly gateway: PaymentGateway,
    private readonly queue: MessageQueue,
  ) {}

  async pay(orderId: string, cardToken: string) {
    const order = await this.repo.findById(orderId);
    if (order.status !== OrderStatus.PENDING) {
      throw new BadRequestException('Chỉ thanh toán được đơn đang chờ thanh toán');
    }
    try {
      await this.gateway.charge(cardToken, order.total);
    } catch (e) {
      if (e instanceof PaymentDeclinedError) {
        throw new BadRequestException('Thanh toán bị từ chối'); // đơn vẫn PENDING
      }
      throw e;
    }
    order.status = OrderStatus.PAID;
    await this.repo.save(order);
    // gửi biên nhận bất đồng bộ, không chờ kết quả
    await this.queue.publish('order.paid', { orderId: order.id });
    return order;
  }

  async ship(orderId: string) {
    const order = await this.repo.findById(orderId);
    if (order.status !== OrderStatus.PAID) throw new BadRequestException('Đơn chưa thanh toán');
    order.status = OrderStatus.SHIPPED;
    await this.repo.save(order);
    return order;
  }

  async cancel(orderId: string) {
    const order = await this.repo.findById(orderId);
    if (order.status === OrderStatus.PENDING) {
      order.status = OrderStatus.CANCELLED;
    } else if (order.status === OrderStatus.PAID) {
      await this.gateway.refund(order.id, order.total);
      order.status = OrderStatus.CANCELLED;
    } else {
      throw new BadRequestException('Không thể hủy đơn ở trạng thái ' + order.status);
    }
    await this.repo.save(order);
    return order;
  }

  async confirmDelivery(orderId: string) {
    const order = await this.repo.findById(orderId);
    if (order.status !== OrderStatus.SHIPPED) throw new BadRequestException('Đơn chưa giao');
    order.status = OrderStatus.DELIVERED;
    await this.repo.save(order);
    return order;
  }

  // mỗi giờ: đơn PENDING quá 24 giờ thì hết hạn
  @Cron('0 * * * *')
  async expirePending() {
    const stale = await this.repo.findPendingOlderThan(24);
    for (const order of stale) {
      order.status = OrderStatus.EXPIRED;
      await this.repo.save(order);
    }
  }
}
