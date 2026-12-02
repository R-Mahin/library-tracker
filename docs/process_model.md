# Process Model

## Chosen Model: Incremental Model

The **Incremental Model** is chosen for developing Library Tracker because the system is divided into small, independent functional modules (Books, Members, Borrow, Return, Search, and Overdue Report). Each increment delivers a working, tested slice of the application—starting with the core domain logic and database layer, followed by one feature module per branch—allowing each module to be built, verified with unit and integration tests, and merged cleanly before moving to the next increment.
