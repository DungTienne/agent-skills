import { Controller, Param, Post, Body, HttpCode } from '@nestjs/common';
import { OrderService } from './order.service';

@Controller('orders')
export class OrderController {
  constructor(private readonly orders: OrderService) {}

  @Post(':id/pay')
  @HttpCode(200)
  async pay(@Param('id') id: string, @Body() body: { cardToken: string }) {
    const order = await this.orders.pay(id, body.cardToken);
    return { id: order.id, status: order.status };
  }

  @Post(':id/ship')
  async ship(@Param('id') id: string) {
    return this.orders.ship(id);
  }

  @Post(':id/cancel')
  async cancel(@Param('id') id: string) {
    return this.orders.cancel(id);
  }

  @Post(':id/confirm-delivery')
  async confirmDelivery(@Param('id') id: string) {
    return this.orders.confirmDelivery(id);
  }
}
