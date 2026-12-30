# UniConnect v1.0 — Student application

UniConnect is a fictional university portal for the Computer Systems Security individual assignment. This assessment build is not production software. Run it only inside an isolated VM or approved isolated server, with fictional data. Do not expose its ports to shared/public networks. Never use real credentials or records.

## Setup (Kali Linux / VMware)

1. Use a NAT network for downloading dependencies, disable port forwarding, and take a VMware snapshot. Switch to host-only or disconnect the virtual network after installation if possible. Use a browser inside the VM. Do not run on the host OS.
2. Extract the ZIP inside the VM, open a terminal and enter the extracted `UniConnect` directory (the path may differ).

```bash
sudo apt update
sudo apt install -y python3 python3-venv postgresql unzip
sudo systemctl start postgresql
pg_lsclusters
```

Check the online PostgreSQL cluster and port. The examples assume 5432. Use a fresh database and a dedicated local account (not the postgres superuser). Open the PostgreSQL console:

```bash
sudo -u postgres psql
```

At the SQL prompt:

```sql
CREATE ROLE uniconnect_lab LOGIN;
\password uniconnect_lab
CREATE DATABASE uniconnect OWNER uniconnect_lab;
\q
```

Choose your own database password. If the role/database already exists, consult the lecturer before reusing it. From the project folder, initialize the fresh database once:

```bash
psql -h 127.0.0.1 -U uniconnect_lab -d uniconnect -f schema.sql -v ON_ERROR_STOP=1
psql -h 127.0.0.1 -U uniconnect_lab -d uniconnect -f seed.sql -v ON_ERROR_STOP=1
```

Enter the database password when prompted. Do not reimport into a database containing your work.

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
export DB_HOST=127.0.0.1
export DB_PORT=5432
export DB_NAME=uniconnect
export DB_USER=uniconnect_lab
read -rs -p 'Database password: ' DB_PASS; echo
export DB_PASS
python app.py
```

Open http://127.0.0.1:5000 in Firefox inside the VM. Keep the terminal running. Ctrl+C stops the server. When restarting in a new terminal, reactivate the venv and set the database variables again. For other compatible guest operating systems, use equivalent commands and environment variables.

## Lab accounts

| Username | Password | Role |
| --- | --- | --- |
| student01 | Student123 | Student |
| student02 | Student456 | Student |
| lecturer01 | Lecturer123 | Lecturer |
| lecturer02 | Lecturer456 | Lecturer |
| admin01 | Admin123 | Administrator |

These are fictional lab accounts only. Never reuse these passwords elsewhere.

## Troubleshooting

- Connection refused: check `pg_lsclusters`, service status and port.
- Authentication failure: verify DB_USER, DB_NAME and DB_PASS; test using psql with the same parameters.
- Missing module: activate venv and reinstall requirements; do not use `--break-system-packages`. If binary driver installation fails, consult the lecturer; the `psycopg` source installation may require `libpq5` and a compatible Python environment.
- Missing tables: check that schema and seed were successfully imported in the correct database.
- Port 5000 occupied: stop the existing process or consult your lecturer. Do not bind to all interfaces.

## Preserve the baseline

Before making changes, take a VM snapshot or archive the original project and back up the database (`pg_dump`). Maintain a separate working copy and database for modifications. Never submit database passwords or session tokens. Use only non-destructive tests in your assigned environment. Read `FUNCTIONAL_SPECIFICATION.md` for expected behavior. No security assessment answers are provided.
