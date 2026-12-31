
# UniConnect v1.0 - Student Application

## Overview

UniConnect is a fictional university portal developed for the Computer Systems Security (CSS) individual assignment.

The application provides a simulated university environment where students, lecturers and administrators can perform different academic and administrative activities.

Students are required to independently assess the system, identify security weaknesses, implement appropriate security improvements and evaluate their effectiveness.

> **Important:** This application is designed for educational purposes only and is not suitable for production use. All security testing must be conducted within an authorized and isolated lab environment.

## User Roles

### Student
- View academic records and attendance.
- Manage personal profiles.
- Submit support tickets.
- Access personal documents.

### Lecturer
- View assigned modules.
- Manage student academic records and attendance.
- Respond to support tickets.

### Administrator
- Access administrative functions.
- Manage system users and records.
- Monitor system activities.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS and Jinja2 |
| Backend | Python and Flask |
| Database | PostgreSQL |
| Database Driver | Psycopg 3 |

## Lab Requirements

- Any compatible guest operating system.
- Virtual machine or approved isolated server.
- Python 3.
- PostgreSQL.
- Git.
- Web browser.
- Internet connection for downloading dependencies.

VMware, VirtualBox, Hyper-V, UTM and other suitable virtualization platforms are acceptable.

The commands provided below use Debian-based Linux, such as Kali Linux or Ubuntu, as an example.

**Do not install or run this application directly on your host operating system.**

## Installation and Setup

### Step 1: Prepare the Lab Environment

For virtual machines, use NAT networking without port forwarding while downloading dependencies. Avoid bridged networking and public network exposure.

Open a terminal and enter the Bash shell:

```bash
bash
```

Install the required packages if they are not already installed:

```bash
sudo apt update
sudo apt install git python3 python3-pip python3-venv postgresql unzip
```

### Step 2: Download the Source Code

#### Option A: Clone from GitHub (Recommended)

```bash
cd ~
git clone https://github.com/sn4mhkkkkk/CSS_UniConnectV1.git UniConnect
cd UniConnect
ls -la
```

#### Option B: Download ZIP

1. Open this GitHub repository.
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Extract the ZIP file inside your lab environment.
5. Rename the extracted folder to `UniConnect` if necessary.
6. Open a terminal inside the extracted folder.

### Step 3: Start PostgreSQL

```bash
sudo systemctl start postgresql
pg_lsclusters
```

Ensure that the PostgreSQL cluster is online.

The following instructions assume PostgreSQL is running on port `5432`. If your configuration uses another port, update the corresponding commands.

### Step 4: Create the Database

Open the PostgreSQL console:

```bash
sudo -u postgres psql -p 5432
```

Enter the following commands individually:

```sql
CREATE ROLE uniconnect_lab LOGIN;
\password uniconnect_lab
CREATE DATABASE uniconnect OWNER uniconnect_lab;
\q
```

Choose your own local database password when prompted.

Do not reuse your personal or university account password.

### Step 5: Import the Database Schema and Sample Data

Ensure that you are inside the UniConnect project directory.

```bash
cd ~/UniConnect
```

Import the database schema:

```bash
psql -h 127.0.0.1 -p 5432 -U uniconnect_lab -d uniconnect -v ON_ERROR_STOP=1 -f schema.sql
```

Import the sample data:

```bash
psql -h 127.0.0.1 -p 5432 -U uniconnect_lab -d uniconnect -v ON_ERROR_STOP=1 -f seed.sql
```

Enter your PostgreSQL database password when prompted.

Verify that the database tables have been created:

```bash
psql -h 127.0.0.1 -p 5432 -U uniconnect_lab -d uniconnect -c "\dt"
```

Eight database tables should be displayed.

> Import the schema and sample data only once on a fresh database. Reimporting may remove existing work.

### Step 6: Create a Python Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

Ensure that `(venv)` appears in your terminal prompt.

#### Alternative Method: If ensurepip Fails

If the normal virtual environment creation fails due to an `ensurepip` error, the following alternative may be used if your system already has a working pip installation.

Rename the incomplete virtual environment first, if it exists:

```bash
mv venv venv-incomplete
```

Then run:

```bash
python3 -m venv --without-pip venv
python3 -m pip --python venv install pip
source venv/bin/activate
```

Do not modify system Python packages.

### Step 7: Install Application Dependencies

```bash
python -m pip install -r requirements.txt
```

Verify the installation:

```bash
python -c "import flask, psycopg; print('Dependencies OK')"
```

After installation, disconnect the virtual network if internet access is no longer required.

### Step 8: Configure the Database Connection

Run the following commands individually in the same Bash terminal:

```bash
export DB_HOST=127.0.0.1
export DB_PORT=5432
export DB_NAME=uniconnect
export DB_USER=uniconnect_lab
read -rs -p "Database password: " DB_PASS
echo
export DB_PASS
```

Enter the database password created in Step 4 when prompted.

The password will not be displayed while typing.

### Step 9: Run UniConnect

```bash
python app.py
```

Open a web browser inside your lab environment and navigate to:

```text
http://127.0.0.1:5000
```

Keep the terminal running while using the application.

## Default Lab Accounts

| Username | Password | Role |
|---|---|---|
| student01 | Student123 | Student |
| student02 | Student456 | Student |
| lecturer01 | Lecturer123 | Lecturer |
| lecturer02 | Lecturer456 | Lecturer |
| admin01 | Admin123 | Administrator |

These accounts are fictional and provided for educational testing purposes only.

## Restarting the Application

You do not need to repeat the full installation process every time you restart your virtual machine.

Open a terminal and run:

```bash
bash
sudo systemctl start postgresql
cd ~/UniConnect
source venv/bin/activate
```

Repeat Step 8 to configure your database connection variables.

Then launch UniConnect:

```bash
python app.py
```

To stop the application, press `Ctrl+C` in the terminal.

## Troubleshooting

| Problem | Recommended Action |
|---|---|
| PostgreSQL connection refused | Check the database service, cluster status and port. |
| Password authentication failed | Verify the database username and password. |
| Database tables missing | Check whether schema.sql and seed.sql were imported successfully. |
| ensurepip error | Follow the alternative virtual environment method in Step 6. |
| Python module not found | Activate the virtual environment and reinstall requirements.txt. |
| Package installation error | Consult your lecturer before modifying system packages. |
| Port 5000 already in use | Stop your previous Flask instance before restarting the application. |
| HTML or CSS not displayed | Verify that the templates and static folders are present. |

### PostgreSQL SSL Connection Issues

If you experience an SSL negotiation error when connecting to the PostgreSQL database, consult your lecturer.

For an approved isolated lab environment where PostgreSQL runs exclusively on `127.0.0.1`, a temporary terminal-specific workaround may be used if necessary:

```bash
export PGSSLMODE=disable
```

Retry the connection in the same terminal.

Remove the temporary setting when it is no longer required:

```bash
unset PGSSLMODE
```

Never apply this workaround globally or to remote database connections.

## Individual Assignment Guidelines

Students are expected to:

1. Successfully deploy the UniConnect application.
2. Understand the intended functionality of the system.
3. Establish and document the original system baseline.
4. Independently investigate and validate security weaknesses.
5. Evaluate the risks and potential impacts of their findings.
6. Implement appropriate security improvements.
7. Compare the system behavior before and after implementation.
8. Document their methodology, findings and evidence.

Refer to the official individual assignment brief for the complete assessment requirements, deliverables and marking criteria.

Read `FUNCTIONAL_SPECIFICATION.md` to understand the expected functionality of the application.

No vulnerability mapping, exploitation steps or security remediation solutions are provided.

## Preserve the Original System

Before modifying the application:

- Keep an unchanged copy of the original source code.
- Create a virtual machine snapshot where possible.
- Back up the original database.
- Maintain a separate working copy for implementation.
- Record your baseline testing results.

Example database backup:

```bash
pg_dump -h 127.0.0.1 -p 5432 -U uniconnect_lab -d uniconnect -Fc -f ~/uniconnect_baseline.dump
```

## Rules of Engagement

- Conduct testing only within your authorized lab environment.
- Use fictional information and test accounts only.
- Do not target other students' systems.
- Do not expose the application to public or shared networks.
- Do not perform destructive testing.
- Do not publish assignment solutions publicly.
- Do not include database passwords, session tokens or personal credentials in submissions.

## Module Information

**Module:** Computer Systems Security (CSS)

**Class:** Computer Systems Security (CT013-3-3-CSS)

**Application:** UniConnect v1.0

**Purpose:** Individual Assignment and Security Assessment

**Institution:** Asia Pacific University of Technology & Innovation (APU)

---

Developed for educational and authorized security assessment purposes only.
