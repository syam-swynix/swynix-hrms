# Swynix HRMS

Custom HRMS application for Swynix, based on Frappe HRMS.

## About

This is a customized version of Frappe HRMS tailored for Swynix's requirements.

## Features

- All standard Frappe HRMS features
- Custom Swynix modifications
- Enhanced employee management
- Payroll processing
- Leave management
- Attendance tracking
- Shift management

## Installation

### Prerequisites
- Frappe Bench installed
- ERPNext installed (recommended)

### Quick Install
```bash
# Get the app
bench get-app https://github.com/YOUR_USERNAME/swynix-hrms.git

# Install on your site
bench --site your-site-name install-app swynix_hrms

# Migrate
bench --site your-site-name migrate

# Clear cache
bench --site your-site-name clear-cache
```

### From Scratch
```bash
# Create new bench
bench init my-bench --frappe-branch version-15

# Create site
cd my-bench
bench new-site mysite.local

# Get ERPNext (optional but recommended)
bench get-app erpnext --branch version-15

# Get Swynix HRMS
bench get-app https://github.com/syam-swynix/swynix-hrms.git

# Install apps
bench --site mysite.local install-app erpnext
bench --site mysite.local install-app swynix_hrms

# Start bench
bench start
```

## Usage

After installation, access your site at `http://your-site:8000`

Default credentials:
- Username: Administrator
- Password: (the one you set during site creation)

## Updates

To update Swynix HRMS:
```bash
cd ~/your-bench-name
bench get-app https://github.com/YOUR_USERNAME/swynix-hrms.git
bench --site your-site-name migrate
```

## Configuration

Configure HRMS settings from:
- HR Settings
- Payroll Settings
- Leave Settings
- Attendance Settings

## License

GNU General Public License v3.0

## Credits

Based on Frappe HRMS by Frappe Technologies Pvt. Ltd.

## Support

For issues and support, please create an issue on GitHub.

## Version

Current Version: 1.0.0-swynix
