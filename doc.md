uv python install 3.12

uv init --no-package --python 3.12 waretrack

cd waretrack

uv sync

uv add rich numpy matplotlib

uv add --dev pytest ruff

uv run main.py

Flow:
Supplier -> Inbound / Stock In -> Warehouse Inventory -> FIFO Allocation -> Outbound / Stock Out -> Reporting

Business Rules:

1. Setiap Product Wajib ada SKU
2. Nama product tidak boleh kosong
3. Harga product tidak boleh negative
4. Jumlah barang masuk/keluar tidak boleh negative
5. Stock out harus menggunakan metode FIFO
6. Product yang sudah ada transaksi tidak boleh di delete (archive)

Database Entities:

products

- PK sku
- name
- category
- unit_price
- minimum_stock
- is_active

locations

- PK location_id
- name
- capacity

batches

- PK batch_id
- FK product_sku
- FK location_id
- quantity
- received_at

transactions

- PK transaction_id
- FK product_sku
- type / quantity
- reference
- created_at

stock_allocations

- FK transaction_id
- FK batch_id
- quantity

Buat report: ERD, Flowchart, problem statement, FR
