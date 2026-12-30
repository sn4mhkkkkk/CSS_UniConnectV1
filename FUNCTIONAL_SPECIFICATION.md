# UniConnect — Functional specification

The university expects the following behavior before approving deployment. The supplied assessment build must be independently evaluated against these requirements. These describe the desired behavior, not a guarantee of the current implementation.

| Function | Student | Lecturer | Administrator |
| --- | --- | --- | --- |
| Sign in / sign out | Own account | Own account | Own account |
| Profile | View/edit own private details | View/edit own; assigned students where needed | Manage records as required |
| Directory | Search names and roles | Search names and roles | Search names and roles |
| Academic results / attendance | View own | View/update only assigned modules | View/update all |
| Documents | Upload/download own academic PDF or text files up to 1 MB | Review assigned student files | Review all |
| Support tickets | Create and view own | Review and respond | Review and respond |
| Account roles and activity log | No access | No access | Manage roles and review logs |
| Password change | Own account | Own account | Own account |

Expected: protect private academic information, maintain accurate records, prevent unauthorized actions, preserve accountability, handle invalid inputs safely and retain usable workflows. A student's directory entry does not grant permission to inspect private profile data. A lecturer's assignment to one module does not grant permission to modify another module. Account changes should take effect appropriately. The database and application operate locally inside the approved environment.

Sample data: Alex Tan and Maya Lim are enrolled in CSS301 and DBS301. Robin Lee teaches CSS301; Casey Wong teaches DBS301. Jordan Noor is the administrator. All data are fictional. Students should create a fictional ticket or record with their assigned identifier to demonstrate their own work. Do not test other students' deployments.
