# Manual Testing Notes

The academic project report documents manual functional, validation, integration, access-control, and path testing on one Windows 11 machine using Python 3.14.3, Tcl/Tk 8.6.15, and SQLite 3.47.2.

The following behaviours were reported as checked:

| Area | Behaviour checked |
|---|---|
| Login | Empty credentials and incorrect password are rejected |
| Roles | Admin and Librarian dashboards show the signed-in role |
| Access control | Librarian cannot open reports or delete books/members |
| Delete protection | A book/member with issue history cannot be deleted |
| Book form | Blank fields and invalid/negative copy counts are rejected |
| Member form | Blank fields, invalid phone length, malformed email, and duplicate email are rejected |
| Issue rules | Unknown member/book IDs, no available stock, and duplicate active issue are rejected |
| Stock update | Available copy count decreases on issue and increases on return |
| Return | On-time return produces a zero fine |
| Fine calculation | Late return calculates Rs. 5 per late calendar day |
| Reports | Admin report displays summary figures and issue/fine history |

The report also describes control-flow path testing of `issue_book()` with a cyclomatic complexity of 5.

**Important:** These are manual checks documented in the academic report. This repository does not include an automated test suite, and the results do not establish production-level reliability.
