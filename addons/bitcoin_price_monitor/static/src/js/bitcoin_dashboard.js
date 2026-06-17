/** @odoo-module **/

import { Component, onWillStart, onMounted, onWillUnmount, useRef, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { loadJS } from "@web/core/assets";

class BitcoinDashboard extends Component {
    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.priceChartRef = useRef("priceChart");
        this.chart = null;
        this.refreshInterval = null;

        this.state = useState({
            monitor: null,
            history: [],
            isUpdating: false,
            isRefreshing: false,
        });

        onWillStart(async () => {
            await loadJS("https://cdn.jsdelivr.net/npm/chart.js");
            await this.loadMonitor();
        });

        onMounted(() => {
            this.renderChart();

            this.refreshInterval = setInterval(async () => {
                await this.loadMonitor(true);
            }, 30000);
        });

        onWillUnmount(() => {
            if (this.refreshInterval) {
                clearInterval(this.refreshInterval);
            }

            if (this.chart) {
                this.chart.destroy();
            }
        });
    }

    async loadMonitor(silent = false) {
        if (!silent) {
            this.state.isRefreshing = true;
        }

        const records = await this.orm.searchRead(
            "bitcoin.monitor",
            [],
            [
                "name",
                "last_price",
                "last_change_24h",
                "last_update",
                "status",
                "sample_count",
                "alert_threshold",
                "alert_active",
                "last_alert",
            ],
            { limit: 1 }
        );

        this.state.monitor = records.length ? records[0] : null;

        if (records.length) {
            records[0].formatted_price = records[0].last_price.toLocaleString("ca-ES", {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2,
            });
        }


        this.state.history = await this.orm.searchRead(
            "bitcoin.price.history",
            [],
            ["timestamp", "price", "change_24h"],
            {
                limit: 10,
                order: "timestamp desc",
            }
        );

        this.renderChart();

        this.state.isRefreshing = false;
    }

    renderChart() {
        if (!this.priceChartRef.el || !window.Chart || !this.state.history.length) {
            return;
        }

        const labels = this.state.history.map((item) => {
            const date = new Date(item.timestamp);
            return date.toLocaleString("ca-ES", {
                day: "2-digit",
                month: "2-digit",
                hour: "2-digit",
                minute: "2-digit",
            });
        });

        const prices = this.state.history.map((item) => item.price);

        if (this.chart) {
            this.chart.destroy();
        }

        this.chart = new window.Chart(this.priceChartRef.el, {
            type: "line",
            data: {
                labels: labels,
                datasets: [{
                    label: "Bitcoin price (€)",
                    data: prices,
                    tension: 0.35,
                    borderWidth: 3,
                    pointRadius: 3,
                    pointHoverRadius: 6,
                    fill: false,
                }],
            },
            options: {
                responsive: true,
                interaction: {
                    mode: "index",
                    intersect: false,
                },
                plugins: {
                    legend: {
                        display: true,
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                const value = context.parsed.y;
                                return "Price: " + value.toLocaleString("ca-ES") + " €";
                            },
                        },
                    },
                },
                scales: {
                    y: {
                        beginAtZero: false,
                        ticks: {
                            callback: function(value) {
                                return value.toLocaleString("ca-ES") + " €";
                            },
                        },
                    },
                },
            },
        });
    }

    async updatePrice() {
        if (!this.state.monitor || this.state.isUpdating) {
            return;
        }

        this.state.isUpdating = true;

        await this.orm.call(
            "bitcoin.monitor",
            "action_update_price",
            [[this.state.monitor.id]]
        );

        await this.loadMonitor(true);

        this.state.isUpdating = false;

        this.notification.add("Bitcoin price updated successfully", {
            type: "success",
        });
    }
}

BitcoinDashboard.template = "bitcoin_price_monitor.BitcoinDashboard";

registry.category("actions").add("bitcoin_price_monitor.dashboard", BitcoinDashboard);