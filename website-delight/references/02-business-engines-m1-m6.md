# Business Engines (M1–M6) & Industry Conversion Patterns

Select the matching functional engine for public conversion surfaces (adapt labels to `LOCALE`; **never expose internal engine codes like M1–M6 in public UI badges/copy**):

## M1 — Order & F&B Engine
- **Core Pages:** `/`, `/menu`, `/lokasi`, `/keranjang`, `/checkout` (plus optional `/langganan` or `/reservasi`).
- **Signature Mechanics:** Category filter tabs, item customization modal (spice level, size, add-ons), persistent order-type toggle (`Pickup` / `Delivery` with radius/fee logic), live cart badge, and pre-filled WhatsApp or checkout order summary.

## M2 — Scheduled Booking & Appointment Engine
- **Core Pages:** `/`, `/layanan`, `/booking`, `/lokasi`, `/tentang`.
- **Signature Mechanics:** 3-to-4 step booking wizard (1. Service -> 2. Staff/Practitioner -> 3. Date & Time Slot picker with disabled/full slots -> 4. Client details + SLA confirmation).

## M3 — Catalog & Inquiry / Retail Engine
- **Core Pages:** `/`, `/katalog`, `/produk/[slug]`, `/tentang`, `/kontak` (plus `/keranjang` if full e-commerce).
- **Signature Mechanics:** Multi-criteria filter + sort, honest condition/grade badges, size/compatibility guide, interactive price/quantity estimator, and transparent trust policies.

## M4 — Unit Listing & Rental/Property Engine
- **Core Pages:** `/`, `/unit`, `/unit/[slug]`, `/syarat`, `/kontak`.
- **Signature Mechanics:** Sticky multi-filter bar (capacity, location, price range, duration), real-time status badges (`AVAILABLE`, `BOOKED`, `SOLD` dimmed), honest pros-and-cons box, and date-range availability inquiry.

## M5 — B2B Company Profile & Lead-Gen Engine
- **Core Pages:** `/`, `/layanan`, `/portofolio`, `/proses-kerja`, `/kontak` (RFQ Form).
- **Signature Mechanics:** Numbered metrics strip, Problem -> Intervention -> Measurable Result case studies, transparent workflow timeline, compliance slots (`[SLOT: ...]`), and structured RFQ form.

## M6 — Portfolio & Creative Service Engine
- **Core Pages:** `/`, `/karya`, `/karya/[slug]`, `/paket`, `/brief`, `/tentang`.
- **Signature Mechanics:** Showreel/masonry gallery with category filters, tiered packages with explicit deliverables and revision limits, monthly availability counter, and structured project brief form.
