-- Hệ thống quản lý thư viện (PostgreSQL)

CREATE TABLE doc_gia (
    doc_gia_id   BIGINT PRIMARY KEY,
    ho_ten       VARCHAR(100) NOT NULL,
    email        VARCHAR(255) NOT NULL UNIQUE,
    thanh_pho    VARCHAR(50),
    ma_buu_dien  VARCHAR(10)          -- mã bưu điện xác định thành phố
);

CREATE TABLE the_loai (
    the_loai_id      INT PRIMARY KEY,
    ten              VARCHAR(50) NOT NULL,
    the_loai_cha_id  INT NULL REFERENCES the_loai(the_loai_id)
);

CREATE TABLE sach (
    sach_id      BIGINT PRIMARY KEY,
    isbn         VARCHAR(20) NOT NULL UNIQUE,
    tieu_de      VARCHAR(255) NOT NULL,
    the_loai_id  INT NOT NULL REFERENCES the_loai(the_loai_id),
    tac_gia      VARCHAR(500)         -- danh sách tác giả, phân cách bằng dấu phẩy
);

CREATE TABLE ban_sao (
    ban_sao_id   BIGINT PRIMARY KEY,
    sach_id      BIGINT NOT NULL REFERENCES sach(sach_id),
    vi_tri_ke    VARCHAR(20),
    tinh_trang   VARCHAR(20) NOT NULL
);

CREATE TABLE phieu_muon (
    phieu_muon_id  BIGINT PRIMARY KEY,
    doc_gia_id     BIGINT NOT NULL REFERENCES doc_gia(doc_gia_id),
    ngay_muon      DATE NOT NULL,
    han_tra        DATE NOT NULL
);

CREATE TABLE chi_tiet_muon (
    phieu_muon_id  BIGINT NOT NULL REFERENCES phieu_muon(phieu_muon_id),
    ban_sao_id     BIGINT NOT NULL REFERENCES ban_sao(ban_sao_id),
    ngay_tra       DATE NULL,         -- NULL = chưa trả
    tien_phat      DECIMAL(10,2) NOT NULL DEFAULT 0,
    PRIMARY KEY (phieu_muon_id, ban_sao_id)
);
