# berth

Harbour inspectors record the state of moored boats on a tablet. The tablet often has no network for hours. It creates the inspections, their photos and their fees itself, and sends them later. Two tablets can work on the same quay.

- The server will keep the data in PostgreSQL 16. There is no schema yet.
- A fee is in euro or in Danish krone.
- Each quay has opening hours, in the local time of its harbour.
- An inspection is open, passed or failed. The authority fixed these three words by law.
- The service stops from 02:00 to 03:00 each night for a release. The harbours agreed to this.
- One harbour authority uses the product. It records about 40 inspections a day.

Tests: `npm test`.
