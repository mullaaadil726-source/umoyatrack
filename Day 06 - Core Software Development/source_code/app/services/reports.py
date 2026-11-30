"""Management reports (FR-24, FR-25)."""
import csv
import io
from datetime import date

from app import repositories as repo
from app.services import clock
from app.services.errors import ValidationError


def status_summary(conn, day=None):
    """Parcels per status as at the end of day (YYYY-MM-DD); default today."""
    day = day or clock.now()[:10]
    try:
        date.fromisoformat(day)
    except ValueError:
        raise ValidationError({"day": "Enter the date as YYYY-MM-DD."})
    rows = repo.status_counts_as_of(conn, day + " 23:59:59")
    return {"day": day, "rows": [(r["status_code"], r["n"]) for r in rows],
            "total": sum(r["n"] for r in rows)}


def status_csv(data):
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["status", "parcels"])
    writer.writerows(data["rows"])
    writer.writerow(["TOTAL", data["total"]])
    return out.getvalue()


def revenue(conn, month):
    """Revenue per customer for a month written YYYY-MM."""
    if len(month) != 7 or month[4] != "-" or not (
            month[:4] + month[5:]).isdigit():
        raise ValidationError({"month": "Enter the month as YYYY-MM."})
    rows = repo.revenue_by_customer(conn, month)
    return {"rows": rows,
            "count": sum(r["waybill_count"] for r in rows),
            "total_cents": sum(r["revenue_cents"] for r in rows)}


def revenue_csv(data):
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["customer_id", "company", "waybills", "revenue_rand"])
    for r in data["rows"]:
        writer.writerow([r["customer_id"], r["company_name"],
                         r["waybill_count"],
                         "%.2f" % (r["revenue_cents"] / 100)])
    writer.writerow(["TOTAL", "", data["count"],
                     "%.2f" % (data["total_cents"] / 100)])
    return out.getvalue()
