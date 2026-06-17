from odoo import models, fields
import requests
from datetime import timedelta
import random
import logging

_logger = logging.getLogger(__name__)

class BitcoinMonitor(models.Model):
    _name = "bitcoin.monitor"
    _description = "Bitcoin Monitor"

    name = fields.Char(
        string="Name",
        default="Bitcoin Monitor",
        required=True,
    )

    last_price = fields.Float(
        string="Last Price (€)",
        digits=(16, 2),
        readonly=True,
    )

    last_change_24h = fields.Float(
        string="24h Change (%)",
        digits=(16, 2),
        readonly=True,
    )

    last_update = fields.Datetime(
        string="Last Update",
        readonly=True,
    )

    status = fields.Selection(
    [
        ("ok", "OK"),
        ("error", "API Error"),
    ],
    string="Status",
    default="ok",
    readonly=True,
    )

    sample_count = fields.Integer(
        string="Samples",
        compute="_compute_sample_count",
    )

    alert_threshold = fields.Float(
        string="Alert Threshold (%)",
        default=5.0,
    )

    alert_active = fields.Boolean(
        string="Alerts Enabled",
        default=True,
    )

    last_alert = fields.Char(
        string="Last Alert",
        readonly=True,
    )

    def _compute_sample_count(self):
        for monitor in self:
            monitor.sample_count = self.env["bitcoin.price.history"].search_count([
                ("monitor_id", "=", monitor.id)
            ])

    def action_update_price(self):
        url = "http://fastapi:8000/bitcoin/price"

        for monitor in self:
            try:
                previous_history = self.env["bitcoin.price.history"].search(
                    [("monitor_id", "=", monitor.id)],
                    order="timestamp desc",
                    limit=1,
                )

                previous_price = previous_history.price if previous_history else 0.0

                response = requests.get(url, timeout=10)
                response.raise_for_status()
                data = response.json()

                price = data["price"]
                change_24h = data["change_24h"]

                alert_message = False

                if monitor.alert_active and previous_price:
                    variation = ((price - previous_price) / previous_price) * 100

                    _logger.info("Previous: %s", previous_price)
                    _logger.info("Current : %s", price)
                    _logger.info("Variation: %.2f%%", variation)

                    if abs(variation) >= monitor.alert_threshold:
                        direction = "increased" if variation > 0 else "decreased"
                        alert_message = (
                            f"Bitcoin {direction} {abs(variation):.2f}% "
                            f"since the previous sample."
                        )

                self.env["bitcoin.price.history"].create({
                    "monitor_id": monitor.id,
                    "price": price,
                    "change_24h": change_24h,
                })

                monitor.write({
                    "last_price": price,
                    "last_change_24h": change_24h,
                    "last_update": fields.Datetime.now(),
                    "status": "ok",
                    "last_alert": alert_message or False,
                })

            except Exception:
                monitor.write({
                    "status": "error",
                })

    def action_generate_demo_data(self):

        for monitor in self:

            self.env["bitcoin.price.history"].search([
                ("monitor_id", "=", monitor.id)
            ]).unlink()

            base_price = 95000.0
            current_time = fields.Datetime.now() - timedelta(hours=25)

            for _ in range(100):

                variation = random.uniform(-0.5, 0.5)
                base_price *= (1 + variation / 100)

                self.env["bitcoin.price.history"].create({
                    "monitor_id": monitor.id,
                    "timestamp": current_time,
                    "price": round(base_price, 2),
                    "change_24h": random.uniform(-5, 5),
                })

                current_time += timedelta(minutes=15)

            monitor.write({
                "last_price": base_price,
                "last_change_24h": random.uniform(-5, 5),
                "last_update": fields.Datetime.now(),
                "status": "ok",
            })


class BitcoinPriceHistory(models.Model):
    _name = "bitcoin.price.history"
    _description = "Bitcoin Price History"
    _order = "timestamp desc"

    monitor_id = fields.Many2one(
        "bitcoin.monitor",
        string="Monitor",
        required=True,
        ondelete="cascade",
    )

    timestamp = fields.Datetime(
        string="Timestamp",
        required=True,
        default=fields.Datetime.now,
    )

    price = fields.Float(
        string="Price (€)",
        required=True,
        digits=(16, 2),
    )

    change_24h = fields.Float(
        string="24h Change (%)",
        digits=(16, 2),
    )