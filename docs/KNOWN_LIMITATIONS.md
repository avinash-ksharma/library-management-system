# Known Limitations and Future Improvements

The following limitations are part of the current project scope. They should be understood before presenting this application as anything more than an academic/demo project.

## Current limitations

1. **Single-computer use:** the database is a local SQLite file and the application is intended for one user at a time.
2. **No edit or search:** book and member records can be added and viewed, but not edited or searched/filtered.
3. **No user-management screen:** the two demo accounts are created automatically with fixed passwords.
4. **Weak password hashing:** passwords use unsalted SHA-256. There is no password change or recovery flow.
5. **Fixed circulation rules:** the loan period is 7 days and the fine is Rs. 5 per late calendar day.
6. **No borrowing quota:** the application prevents a member from holding the same book twice at once, but does not limit the number of different books held.
7. **No copy-level tracking:** the application tracks counts for each title, not unique physical copies or barcodes.
8. **No staff audit trail:** an issue record does not record which staff account performed the operation.
9. **Basic input checks:** email validation is a simple character check; very large numeric input can cause an unhandled error.
10. **No backup/export/logging:** there is no backup/restore feature, CSV/PDF report export, or activity log.
11. **Limited testing:** the report documents manual testing on one Windows computer. No automated test suite is included.

## Suggested next improvements

- Add edit, search, and filter operations for books and members.
- Add a user-management screen and password-change flow.
- Replace SHA-256 with salted PBKDF2 password hashing.
- Make loan periods and fine rates configurable.
- Add member borrowing limits, renewals, and reservations.
- Track individual book copies with barcodes or QR codes.
- Add due-date reminders, report export, and activity logs.
- Add automated tests and backup/restore.
- Consider a client-server database or web application for multi-user use.
- Improve the interface and package the application for Windows distribution.
