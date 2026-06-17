{
    "name": "Bitcoin Price Monitor",
    "version": "18.0.1.0.0",
    "summary": "Monitor Bitcoin price using FastAPI and public APIs",
    "category": "Tools",
    "author": "Jordi Prim",
    "license": "LGPL-3",
    "depends": ["base","web"],
    "data": [
        "security/ir.model.access.csv",
        "data/bitcoin_monitor_data.xml",
        "views/bitcoin_price_views.xml",
        "data/ir_cron.xml",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
    "application": True,
    "assets": {
        "web.assets_backend": [
            "bitcoin_price_monitor/static/src/js/bitcoin_dashboard.js",
            "bitcoin_price_monitor/static/src/xml/bitcoin_dashboard.xml",
        ],
},
}
