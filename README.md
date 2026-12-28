# ES Disposition & Status Manager for Splunk

**Download:** [es-disposition-and-status-manager-for-splunk_110.tgz](https://github.com/zmour/es_disposition_manager_for_splunk/releases/latest)

Version 1.1.0 - Author: Ali Zemour (ali.zemour@gmail.com)

Manage reviewstatuses.conf from a page instead of a support ticket: add or rename dispositions, edit descriptions, disable default codes, keep a display order and categories, and see how each disposition is used.

## Installation
Install from Splunkbase (or *Apps > Install app from file*) on the search head. The app works right after installation: there is nothing to configure, every page detects the data it needs.

Requires **Splunk Enterprise Security**. Changes need the `admin_all_objects` or ES admin capabilities.

## Pages
- **Overview**: usage of each disposition, 3D map
- **Manage**: create or update, dry run first
- **Guide**: how to use

## How to use it
1. Review usage on *Overview* (unused dispositions are red).
2. On *Manage*, type the stanza, label and description, keep dry run on, submit and read the preview.
3. Switch dry run off and submit again to write. Disabled dispositions disappear from Incident Review.

### Alerting
Every alert ships **disabled**. Open *Settings > Searches, reports, and alerts*, enable the ones you need and add actions:
- **Email**: built in, set the recipients.
- **Microsoft Teams**: use the built-in *Webhook* action with a Teams workflow URL.
- **ServiceNow event or incident**: install the *Splunk Add-on for ServiceNow* and add its *ServiceNow Event Integration* or *ServiceNow Incident Integration* action.

### Requirements and compatibility
Splunk Enterprise 9.2+ and Splunk Cloud Platform. The 3D hero panel needs Dashboard Studio support for custom visualizations (Splunk Cloud 10.1.2507+ / Enterprise 10.2+); on older versions only that panel stays empty.

### Support
Developer supported. Contact: ali.zemour@gmail.com

## Third-party software
three.js (MIT), see LICENSES/three.js-LICENSE.txt.
Splunk Enterprise SDK for Python (Apache 2.0), vendored in lib/splunklib.

## Release notes

### 1.1.0
- New: tab bar with icons on every page.
- New: 3D flow map with stacked layers, icons, animated flows and incident badges (replaces the rotating graph).
- New icons.

## License

Apache-2.0. Bundled libraries keep their own license.
