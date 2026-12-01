# MultySell – Resale Inventory Made Simple

[![Tests](https://github.com/Messtiso/MultySell/actions/workflows/tests.yml/badge.svg)](https://github.com/Messtiso/MultySell/actions/workflows/tests.yml)

A Python-based command-line application designed to help manage and track clothing resale listings across multiple platforms.

This project was built to solve a real-world problem by creating a central system to organise inventory, manage listings, and track sales in a simple and efficient way.

---

## Features

- Add and store resale items with detailed attributes  
- View inventory in a clean, structured format  
- Update listing status (not listed, listed, sold)  
- Track platforms where items are listed  
- Record sold price and platform  
- Edit item details (price, condition, etc.)  
- Remove items (restricted for sold items to preserve history)  
- Input validation for numeric fields  
- Navigation system with "back" functionality across menus  

---

## Screenshot (Main Menu)

![Main Menu](images/menu.png)

---

## Screenshot (Inventory View)

![Inventory](images/inventory.png)

---

## Screenshot (Item Edit)

![Item Edit](images/itemEdit.png)

---

## Technologies Used

- Python  
- SQLite  
- pytest  
- GitHub Actions  
- Git & GitHub  

---

## How to Run

No external packages are needed to run the app; it only uses Python's standard library.

```bash
git clone https://github.com/Messtiso/MultySell.git
cd MultySell
python src/main.py
```

The SQLite database is created automatically at `database/multysell.db` on first run. To use a different file, set the `MULTYSELL_DB` environment variable.

---

## Running the Tests

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest
```

Each test runs against its own temporary database, so your real inventory is never touched. The tests also check that the field whitelist in `update_item_field` blocks SQL injection through column names.

---

## Project Structure

```
MultySell/
├── src/
│   ├── main.py                   # Entry point
│   ├── cli/menu.py               # Menus and user input
│   ├── services/item_service.py  # Business logic and SQL queries
│   └── db/database.py            # Connection and schema
├── tests/                        # pytest suite
└── database/                     # SQLite file (created on first run, not committed)
```

The CLI, service and database layers are kept separate so the logic can be tested without the menus, and a GUI or web front end could reuse the same services.

---

## Example Workflow

1. Add an item with details such as title, brand, and price  
2. Mark the item as listed and specify platforms (e.g. Vinted, Depop)  
3. Update price or details if needed  
4. Mark the item as sold and record final price and platform  
5. Track all inventory and sales from one place  

---

## Future Improvements

- Listing export (copy-ready text for each platform)  
- Inventory sorting and filtering  
- Profit tracking and analytics  
- Improved CLI styling  
- Potential GUI or web-based version

---

## Licence

[MIT](LICENSE)
