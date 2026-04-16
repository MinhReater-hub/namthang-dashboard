import os

from dashboard_namthang_group_executive_vehicle_fleetpro_v3 import app as dash_app

app = dash_app
server = app.server

if __name__ == "__main__":
    port = int(os.getenv("PORT", "10000"))
    app.run(host="0.0.0.0", port=port, debug=False)
