import logging

_logger = logging.getLogger(__name__)


def post_init_hook(env):
    _logger.info("Running post_init_hook...")

    monitor = env.ref(
        "bitcoin_price_monitor.bitcoin_monitor_default",
        raise_if_not_found=False,
    )

    if monitor:
        history_count = env["bitcoin.price.history"].search_count([
            ("monitor_id", "=", monitor.id)
        ])

        if history_count == 0:
            monitor.action_update_price()