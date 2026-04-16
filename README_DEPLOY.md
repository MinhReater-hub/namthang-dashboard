# Deploy bundle for Nam Thang dashboard

## Files included
- `app.py`: wrapper chay Dash web app
- `refresh_data.py`: wrapper cap nhat du lieu SQL -> Excel
- `requirements.txt`: dependency Python
- `.gitignore`: bo qua file tam va secret
- `render.yaml`: khai bao 1 web service + 1 cron job tren Render
- `Dockerfile`: can thiet vi du an dung `pyodbc` + `ODBC Driver 17 for SQL Server`

## Copy these files into your repo root
Ban can de cung cap voi cac file hien tai:
- `dashboard_namthang_group_executive_vehicle_fleetpro_v3.py`
- `sql_output_data_5_vehicle.py`

## Environment variables can set in Render
- `SQL_SERVER`
- `SQL_DATABASE`
- `SQL_USERNAME`
- `SQL_PASSWORD`
- `START_DATE`
- `END_DATE`
- `PORT` (Render tu cap cho web service)

## Recommended cron
`0 23 * * *` = 06:00 sang gio Viet Nam moi ngay.
