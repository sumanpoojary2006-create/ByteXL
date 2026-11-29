## The brief from the campus store

The campus stationery and electronics store wants its products online. Shoppers should be able to see every product with its price, and narrow the list to one category with a single click. Store staff will add and edit products through Django's admin. Behind the page, the list must come from the database, and filtering must happen in the database query, not by looping over products in Python.

![The category in the URL becomes an ORM filter that narrows the list](images/u11-04-catalogue-category-filter.png)

> The category in the URL becomes an ORM filter that narrows the list

You will build a Django project with a `Product` model, an admin, a product list page with category filtering, and a small loading script for the starting stock. Plan for about four hours.

## Part 1: Project and model

Create a project folder `campus-store` with a virtual environment, Django installed and recorded in `requirements.txt`, a project named `store` and an app named `catalogue` registered in `INSTALLED_APPS`.

In `catalogue/models.py`, write a `Product` model:

| Field | Type and rules |
|---|---|
| `name` | Text, at most 120 characters, unique |
| `price` | Money in rupees, up to 99,999.99, stored exactly (not as a float) and never below 1 |
| `category` | One of these choices, stored as the code and displayed as the label: `STA` Stationery, `ELE` Electronics, `BOO` Books, `APP` Apparel |
| `in_stock` | True or false, default true |

Add a `__str__` method returning the name, and `Meta.ordering` by category, then name.

## Part 2: The admin

Register `Product` with a `ModelAdmin` showing name, category, price and in-stock status as columns, with filters on category and in-stock status, a search box over the name, and `in_stock` editable directly in the list.

## Part 3: Loading the starting stock

The store's starting stock is below. The products are typical campus-store items with invented prices.

| Name | Category | Price (Rs) | In stock |
|---|---|---|---|
| A4 Ruled Notebook 200 pages | Stationery | 85.00 | Yes |
| Gel Pen Pack of 5 | Stationery | 60.00 | Yes |
| Scientific Calculator fx-991 | Electronics | 1150.00 | Yes |
| Geometry Box | Stationery | 120.00 | No |
| USB-C Cable 1 m | Electronics | 199.00 | Yes |
| Wireless Mouse | Electronics | 449.00 | No |
| Data Structures Using C (textbook) | Books | 525.00 | Yes |
| Engineering Mathematics Vol. 1 | Books | 640.50 | Yes |
| Let Us Python | Books | 399.00 | Yes |
| College Hoodie | Apparel | 899.00 | Yes |
| College T-shirt | Apparel | 349.00 | Yes |
| Lab Coat | Apparel | 450.00 | No |

Write a Python script, `load_products.py`, in the project folder that creates these products using the ORM. It must:

- be run with `python manage.py shell < load_products.py`;
- hold the stock as a list of tuples in the script and create all products in a single `bulk_create` call;
- be safe to run twice: on a second run it must not create duplicates or crash. Skip any product whose name already exists, and print how many products were created and how many were skipped.

Checkpoints: the first run prints that 12 were created and 0 skipped; the second run prints 0 created and 12 skipped; the admin lists 12 products.

## Part 4: The product list page with category filtering

Route `/products/` to a view `product_list` that renders `catalogue/product_list.html`.

The view reads an optional `category` query parameter:

| Request | Shows |
|---|---|
| `/products/` | All products |
| `/products/?category=ELE` | Only Electronics |
| `/products/?category=XYZ` (unknown code) | All products, and a message `Unknown category, showing all products.` |
| `/products/?category=STA&available=1` | Only Stationery that is in stock |

The filtering must be done with `filter()` on the QuerySet. The view must check the category code against the model's choices, not against a hand-typed list.

The template shows:

- an `<h1>` of `Campus Store`;
- a row of category links, one per category plus `All`, each built with `{% url %}` and a query string, showing the number of products in that category in brackets, for example `Electronics (3)`; the counts come from a single `annotate` query grouped by category;
- the active category's link marked with `class="active"`;
- a table with Name, Category (label, not code), Price formatted as `Rs 1,150.00`, and an `Out of stock` note for unavailable items;
- the line `N products` under the table.

Checkpoints:

| Request | Expected |
|---|---|
| `/products/` | 12 rows; category counts Stationery (3), Electronics (3), Books (3), Apparel (3) |
| `/products/?category=BOO` | 3 rows, all Books; the Books link is active |
| `/products/?category=APP&available=1` | 2 rows |
| `/products/?category=XYZ` | 12 rows and the unknown-category message |
| The calculator's price | `Rs 1,150.00` |

## Reference solution

<!-- onecompiler-django: m04 -->
Try the project yourself first. If you get stuck, or want to check your work, this is a complete working solution. Press **Run**, use the site in the preview, and open the files on the left to read the code. Everything runs in the browser and the project prepares its own database.

<iframe frameBorder="0" height="620" src="https://onecompiler.com/embed/django/45am3kpkx" title="Django project m04" allow="clipboard-read; clipboard-write" width="100%"></iframe>
<!-- /onecompiler-django: m04 -->

## Where to Build This Project

Build this project in a ByteXL Nimbus workspace, a ready-made coding environment that opens in your browser, so nothing needs to be installed on your computer.

1. Go to [bytexl.app/nimbus](https://bytexl.app/nimbus).
2. Click **Create new workspace**.

![The Nimbus dashboard with the Create new workspace button highlighted](https://s3.ap-south-1.amazonaws.com/static.bytexl.app/uploads/44sjn9mdv/content/nimbus-python/01_create_new_workspace.png)

3. In the template window, type **Django** in the search box, click the **Django** card, then click **Next**.

![Search for Django, select the Django card and click Next](images/nimbus-django-pick-template.png)

4. Enter a workspace name, for example `product-catalogue`, and click **Launch Workspace**.

![Enter a workspace name and launch the Django workspace](images/nimbus-django-launch.png)

5. Wait for the workspace to open. The editor is on the left and the terminal is at the bottom. Run the project commands from the terminal and edit your files in the editor.
