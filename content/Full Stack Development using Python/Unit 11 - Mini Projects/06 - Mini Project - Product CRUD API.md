## The brief from the campus store

The campus store is moving to a mobile app built by another student team. That team needs a REST API for the store's products: list and search them, see one, and for store staff only, add, change and remove them. The app team will build against your API using a Postman collection you hand over, so the collection is part of the deliverable: it must document every endpoint and prove, with tests, that each behaves as specified.

![The Product API offers all four CRUD operations with protected writes](images/u11-06-product-crud-map.png)

> The Product API offers all four CRUD operations with protected writes

You will build a complete create, read, update and delete API for products with Django REST Framework, protect the write operations with token authentication, add filtering, search, ordering and pagination, and deliver a tested Postman collection. Plan for about five hours.

## Part 1: Project and model

Create a project folder `store-api` with a virtual environment, and install `django`, `djangorestframework` and `django-filter` (record them in `requirements.txt`). Create a project named `storeapi` and an app named `products`, and add `rest_framework`, `rest_framework.authtoken`, `django_filters` and `products` to `INSTALLED_APPS`.

The `Product` model:

| Field | Rules |
|---|---|
| `name` | Text up to 120 characters, unique |
| `category` | One of `STA` Stationery, `ELE` Electronics, `BOO` Books, `APP` Apparel |
| `price` | Exact decimal, up to 99,999.99, at least 1 |
| `stock` | Whole number, 0 or more, default 0 |
| `is_active` | True or false, default true |
| `created_at`, `updated_at` | Set automatically on creation and on every save |

## Part 2: Serializer

`ProductSerializer` exposes `id`, `name`, `category`, `category_label` (the readable label, read-only), `price`, `stock`, `in_stock` (read-only, true when stock is above 0), `is_active`, `created_at` and `updated_at` (both read-only).

Validation beyond the model's rules:

- `name` is cleaned of surrounding spaces and collapsed inner spaces, and must be at least 3 characters after cleaning;
- `price` above 50,000 is allowed only for the Electronics category; otherwise reject with an error on `price`.

## Part 3: Endpoints and permissions

Use a `ModelViewSet` and a router, with the API under `/api/`.

| Request | Who | Behaviour |
|---|---|---|
| `GET /api/products/` | Anyone | Active products only, paginated 5 per page |
| `GET /api/products/<id>/` | Anyone | One active product; inactive products give 404 |
| `POST /api/products/` | Staff users | Create |
| `PUT`, `PATCH /api/products/<id>/` | Staff users | Update |
| `DELETE /api/products/<id>/` | Staff users | Soft delete: set `is_active` to false and return 204; the row stays in the database |
| `POST /api/token/` | Anyone | Exchange username and password for a token |

Staff users are those with `is_staff = True`. Write a custom permission class, `IsStaffOrReadOnly`, that allows safe methods for everyone and other methods only for authenticated staff users. Non-staff requests to write must get 403, and requests without a token must get 401.

The list supports:

| Parameter | Example |
|---|---|
| Filter by category | `?category=ELE` |
| Price range | `?price__gte=100&price__lte=1000` |
| Only items in stock | `?stock__gt=0` |
| Search name | `?search=cable` |
| Ordering by price, name or stock | `?ordering=-price` |

## Part 4: Data and users

Create two users: `storekeeper` (staff) and `student` (not staff), with passwords of your choice. Load the twelve products from the table below through the API itself, using the storekeeper's token, either from Postman or a short script that uses `requests`. The products are typical store items with invented prices.

| Name | Category | Price | Stock |
|---|---|---|---|
| A4 Ruled Notebook 200 pages | STA | 85.00 | 120 |
| Gel Pen Pack of 5 | STA | 60.00 | 300 |
| Geometry Box | STA | 120.00 | 0 |
| Scientific Calculator fx-991 | ELE | 1150.00 | 25 |
| USB-C Cable 1 m | ELE | 199.00 | 80 |
| Wireless Mouse | ELE | 449.00 | 0 |
| Laptop i5 16 GB | ELE | 58999.00 | 3 |
| Data Structures Using C | BOO | 525.00 | 40 |
| Engineering Mathematics Vol. 1 | BOO | 640.50 | 35 |
| Let Us Python | BOO | 399.00 | 0 |
| College Hoodie | APP | 899.00 | 60 |
| Lab Coat | APP | 450.00 | 15 |

Checkpoints: `GET /api/products/` reports `count` 12 with 5 results on the first page; `?category=ELE&stock__gt=0` returns 3 products; `?ordering=-price` puts the laptop first.

## Part 5: The Postman collection

Build a collection named `Store API` with:

- collection variables `base_url`, `staff_token`, `student_token` and `product_id`;
- a first folder, `Auth`, whose two requests obtain the two tokens and store them in the variables with test scripts;
- a folder `Public`, with requests for the list, each filter, search, ordering, a second page and one product, each with at least one test checking the status and one checking the content;
- a folder `Staff`, which creates a product (storing its id), reads it, updates its stock with `PATCH`, replaces it with `PUT`, soft-deletes it, and confirms it now gives 404;
- a folder `Denied`, which checks that a write without a token gives 401, a write with the student token gives 403, a name of 2 characters gives 400, and a price of 60,000 for a Books item gives 400.

Every request must have a description (Postman's documentation field) explaining what it demonstrates. The collection must pass when run twice in a row.

## Reference solution

Try the project yourself first. When you want to check your work, or you are stuck, open the tabs below: each tab is one file of a working solution.

<!-- widget: sol-p06 -->
<iframe title="Reference solution: Product CRUD API" width="100%" height="640" style="border:0;width:100%;height:640px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;en&quot;&gt;&lt;head&gt;&lt;meta charset=&quot;utf-8&quot;&gt;&lt;meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;&gt;
&lt;style&gt;
*{box-sizing:border-box}html,body{margin:0;height:100%;overflow:hidden}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:8px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;height:100%;display:flex;flex-direction:column}
.top{padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3;display:flex;gap:10px;align-items:center}
.top b{font-size:15px}.top .sp{flex:1}.top button{font:inherit;font-size:13px;border-radius:8px;border:1px solid #2a78d6;background:#fff;color:#2a78d6;padding:2px 12px;cursor:pointer}
.tabs{display:flex;gap:6px;overflow-x:auto;padding:8px 12px;border-bottom:1px solid #e3eefa;flex:none}
.tab{border:1px solid #b9d3f0;background:#fff;border-radius:8px;padding:2px 10px;font:12.5px Consolas,Menlo,monospace;cursor:pointer;color:#2a5d94;white-space:nowrap}
.tab.on{background:#2a78d6;color:#fff;border-color:#2a78d6}.tab.out{font-family:Calibri,sans-serif;border-style:dashed}
.note{flex:none;padding:6px 14px;background:#fff8e6;border-bottom:1px solid #f2e3b3;font-size:13.5px}
.body{flex:1;min-height:0;overflow:auto;background:#f7fafd}
pre{margin:0;padding:10px 14px;font:13px/1.55 Consolas,Menlo,monospace;white-space:pre;tab-size:4}
.ln{display:flex}.ln i{color:#8aa3bd;font-style:normal;width:34px;flex:none;text-align:right;padding-right:10px;user-select:none}
&lt;/style&gt;&lt;/head&gt;&lt;body&gt;
&lt;div class=&quot;card&quot;&gt;&lt;div class=&quot;top&quot;&gt;&lt;b id=&quot;ttl&quot;&gt;&lt;/b&gt;&lt;span class=&quot;sp&quot;&gt;&lt;/span&gt;&lt;button id=&quot;cp&quot;&gt;Copy file&lt;/button&gt;&lt;/div&gt;
&lt;div class=&quot;note&quot; id=&quot;note&quot;&gt;&lt;/div&gt;&lt;div class=&quot;tabs&quot; id=&quot;tabs&quot;&gt;&lt;/div&gt;&lt;div class=&quot;body&quot; id=&quot;body&quot;&gt;&lt;/div&gt;&lt;/div&gt;
&lt;script&gt;
const D={&quot;title&quot;: &quot;Reference solution: Product CRUD API&quot;, &quot;note&quot;: &quot;Build it yourself first. Use these files to check your work, or to get unstuck, then compare them with your own code line by line.&quot;, &quot;files&quot;: [{&quot;name&quot;: &quot;storeapi/settings.py&quot;, &quot;code&quot;: &quot;# storeapi/settings.py  (only the lines you change)\nINSTALLED_APPS = [\n    \&quot;django.contrib.admin\&quot;,\n    \&quot;django.contrib.auth\&quot;,\n    \&quot;django.contrib.contenttypes\&quot;,\n    \&quot;django.contrib.sessions\&quot;,\n    \&quot;django.contrib.messages\&quot;,\n    \&quot;django.contrib.staticfiles\&quot;,\n    \&quot;rest_framework\&quot;,\n    \&quot;rest_framework.authtoken\&quot;,\n    \&quot;django_filters\&quot;,\n    \&quot;products\&quot;,\n]\n\nREST_FRAMEWORK = {\n    \&quot;DEFAULT_AUTHENTICATION_CLASSES\&quot;: [\&quot;rest_framework.authentication.TokenAuthentication\&quot;],\n    \&quot;DEFAULT_PAGINATION_CLASS\&quot;: \&quot;rest_framework.pagination.PageNumberPagination\&quot;,\n    \&quot;PAGE_SIZE\&quot;: 5,\n}&quot;}, {&quot;name&quot;: &quot;products/models.py&quot;, &quot;code&quot;: &quot;from decimal import Decimal\n\nfrom django.core.validators import MinValueValidator\nfrom django.db import models\n\n\nclass Product(models.Model):\n    class Category(models.TextChoices):\n        STATIONERY = \&quot;STA\&quot;, \&quot;Stationery\&quot;\n        ELECTRONICS = \&quot;ELE\&quot;, \&quot;Electronics\&quot;\n        BOOKS = \&quot;BOO\&quot;, \&quot;Books\&quot;\n        APPAREL = \&quot;APP\&quot;, \&quot;Apparel\&quot;\n\n    name = models.CharField(max_length=120, unique=True)\n    category = models.CharField(max_length=3, choices=Category.choices)\n    price = models.DecimalField(max_digits=7, decimal_places=2, validators=[MinValueValidator(Decimal(\&quot;1\&quot;))])\n    stock = models.PositiveIntegerField(default=0)\n    is_active = models.BooleanField(default=True)\n    created_at = models.DateTimeField(auto_now_add=True)\n    updated_at = models.DateTimeField(auto_now=True)\n\n    def __str__(self):\n        return self.name&quot;}, {&quot;name&quot;: &quot;load_products.py&quot;, &quot;code&quot;: &quot;\&quot;\&quot;\&quot;Load the twelve starting products through the API itself.\nRun with the server running:  python load_products.py &lt;storekeeper-token&gt;\n\&quot;\&quot;\&quot;\nimport sys\n\nimport requests\n\nBASE = \&quot;http://127.0.0.1:8000/api\&quot;\nTOKEN = sys.argv[1]\nPRODUCTS = [\n    (\&quot;A4 Ruled Notebook 200 pages\&quot;, \&quot;STA\&quot;, \&quot;85.00\&quot;, 120),\n    (\&quot;Gel Pen Pack of 5\&quot;, \&quot;STA\&quot;, \&quot;60.00\&quot;, 300),\n    (\&quot;Geometry Box\&quot;, \&quot;STA\&quot;, \&quot;120.00\&quot;, 0),\n    (\&quot;Scientific Calculator fx-991\&quot;, \&quot;ELE\&quot;, \&quot;1150.00\&quot;, 25),\n    (\&quot;USB-C Cable 1 m\&quot;, \&quot;ELE\&quot;, \&quot;199.00\&quot;, 80),\n    (\&quot;Wireless Mouse\&quot;, \&quot;ELE\&quot;, \&quot;449.00\&quot;, 0),\n    (\&quot;Laptop i5 16 GB\&quot;, \&quot;ELE\&quot;, \&quot;58999.00\&quot;, 3),\n    (\&quot;Data Structures Using C\&quot;, \&quot;BOO\&quot;, \&quot;525.00\&quot;, 40),\n    (\&quot;Engineering Mathematics Vol. 1\&quot;, \&quot;BOO\&quot;, \&quot;640.50\&quot;, 35),\n    (\&quot;Let Us Python\&quot;, \&quot;BOO\&quot;, \&quot;399.00\&quot;, 0),\n    (\&quot;College Hoodie\&quot;, \&quot;APP\&quot;, \&quot;899.00\&quot;, 60),\n    (\&quot;Lab Coat\&quot;, \&quot;APP\&quot;, \&quot;450.00\&quot;, 15),\n]\n\nfor name, category, price, stock in PRODUCTS:\n    r = requests.post(\n        f\&quot;{BASE}/products/\&quot;,\n        json={\&quot;name\&quot;: name, \&quot;category\&quot;: category, \&quot;price\&quot;: price, \&quot;stock\&quot;: stock},\n        headers={\&quot;Authorization\&quot;: f\&quot;Token {TOKEN}\&quot;},\n    )\n    print(r.status_code, name)&quot;}, {&quot;name&quot;: &quot;products/permissions.py&quot;, &quot;code&quot;: &quot;from rest_framework.permissions import SAFE_METHODS, BasePermission\n\n\nclass IsStaffOrReadOnly(BasePermission):\n    \&quot;\&quot;\&quot;Anyone may read; only authenticated staff may write.\&quot;\&quot;\&quot;\n\n    def has_permission(self, request, view):\n        if request.method in SAFE_METHODS:\n            return True\n        return bool(request.user and request.user.is_authenticated and request.user.is_staff)&quot;}, {&quot;name&quot;: &quot;products/serializers.py&quot;, &quot;code&quot;: &quot;from decimal import Decimal\n\nfrom rest_framework import serializers\n\nfrom .models import Product\n\n\nclass ProductSerializer(serializers.ModelSerializer):\n    category_label = serializers.CharField(source=\&quot;get_category_display\&quot;, read_only=True)\n    in_stock = serializers.SerializerMethodField()\n\n    class Meta:\n        model = Product\n        fields = [\&quot;id\&quot;, \&quot;name\&quot;, \&quot;category\&quot;, \&quot;category_label\&quot;, \&quot;price\&quot;, \&quot;stock\&quot;,\n                  \&quot;in_stock\&quot;, \&quot;is_active\&quot;, \&quot;created_at\&quot;, \&quot;updated_at\&quot;]\n        read_only_fields = [\&quot;created_at\&quot;, \&quot;updated_at\&quot;]\n\n    def get_in_stock(self, obj):\n        return obj.stock &gt; 0\n\n    def validate_name(self, value):\n        value = \&quot; \&quot;.join(value.split())\n        if len(value) &lt; 3:\n            raise serializers.ValidationError(\&quot;Name must be at least 3 characters.\&quot;)\n        return value\n\n    def validate(self, attrs):\n        price = attrs.get(\&quot;price\&quot;, getattr(self.instance, \&quot;price\&quot;, None))\n        category = attrs.get(\&quot;category\&quot;, getattr(self.instance, \&quot;category\&quot;, None))\n        if price is not None and price &gt; Decimal(\&quot;50000\&quot;) and category != Product.Category.ELECTRONICS:\n            raise serializers.ValidationError({\&quot;price\&quot;: \&quot;Only Electronics may cost more than 50,000.\&quot;})\n        return attrs&quot;}, {&quot;name&quot;: &quot;products/urls.py&quot;, &quot;code&quot;: &quot;from django.urls import include, path\nfrom rest_framework.authtoken.views import obtain_auth_token\nfrom rest_framework.routers import DefaultRouter\n\nfrom .views import ProductViewSet\n\nrouter = DefaultRouter()\nrouter.register(\&quot;products\&quot;, ProductViewSet, basename=\&quot;product\&quot;)\n\nurlpatterns = [\n    path(\&quot;token/\&quot;, obtain_auth_token),\n    path(\&quot;\&quot;, include(router.urls)),\n]&quot;}, {&quot;name&quot;: &quot;products/views.py&quot;, &quot;code&quot;: &quot;from django_filters import rest_framework as filters\nfrom rest_framework import viewsets\nfrom rest_framework.filters import OrderingFilter, SearchFilter\n\nfrom .models import Product\nfrom .permissions import IsStaffOrReadOnly\nfrom .serializers import ProductSerializer\n\n\nclass ProductFilter(filters.FilterSet):\n    class Meta:\n        model = Product\n        fields = {\&quot;category\&quot;: [\&quot;exact\&quot;], \&quot;price\&quot;: [\&quot;gte\&quot;, \&quot;lte\&quot;], \&quot;stock\&quot;: [\&quot;gt\&quot;]}\n\n\nclass ProductViewSet(viewsets.ModelViewSet):\n    serializer_class = ProductSerializer\n    permission_classes = [IsStaffOrReadOnly]\n    filter_backends = [filters.DjangoFilterBackend, SearchFilter, OrderingFilter]\n    filterset_class = ProductFilter\n    search_fields = [\&quot;name\&quot;]\n    ordering_fields = [\&quot;price\&quot;, \&quot;name\&quot;, \&quot;stock\&quot;]\n    ordering = [\&quot;id\&quot;]\n\n    def get_queryset(self):\n        return Product.objects.filter(is_active=True)\n\n    def perform_destroy(self, instance):\n        instance.is_active = False      # soft delete: the row stays in the database\n        instance.save()&quot;}, {&quot;name&quot;: &quot;storeapi/urls.py&quot;, &quot;code&quot;: &quot;from django.contrib import admin\nfrom django.urls import include, path\n\nurlpatterns = [\n    path(\&quot;admin/\&quot;, admin.site.urls),\n    path(\&quot;api/\&quot;, include(\&quot;products.urls\&quot;)),\n]&quot;}]};const $=i=&gt;document.getElementById(i);
const esc=s=&gt;s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/&lt;/g,&quot;&amp;lt;&quot;).replace(/&gt;/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;$(&quot;note&quot;).textContent=D.note;
let i=0;
function render(){
 $(&quot;tabs&quot;).innerHTML=D.files.map((f,k)=&gt;`&lt;span class=&quot;tab ${f.out?&quot;out&quot;:&quot;&quot;} ${k===i?&quot;on&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;&gt;${esc(f.name)}&lt;/span&gt;`).join(&quot;&quot;);
 $(&quot;tabs&quot;).querySelectorAll(&quot;.tab&quot;).forEach(t=&gt;t.onclick=()=&gt;{i=+t.dataset.k;render();$(&quot;body&quot;).scrollTop=0});
 const f=D.files[i];$(&quot;body&quot;).innerHTML=&quot;&lt;pre&gt;&quot;+(f.out?esc(f.code):f.code.split(&quot;\n&quot;).map((l,n)=&gt;`&lt;div class=&quot;ln&quot;&gt;&lt;i&gt;${n+1}&lt;/i&gt;${esc(l)||&quot; &quot;}&lt;/div&gt;`).join(&quot;&quot;))+&quot;&lt;/pre&gt;&quot;;
}
$(&quot;cp&quot;).onclick=()=&gt;{const ta=document.createElement(&quot;textarea&quot;);ta.value=D.files[i].code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;);$(&quot;cp&quot;).textContent=&quot;Copied&quot;}catch(e){}ta.remove();setTimeout(()=&gt;$(&quot;cp&quot;).textContent=&quot;Copy file&quot;,1500)};
render();
&lt;/script&gt;&lt;/body&gt;&lt;/html&gt;
"></iframe>

## Where to Build This Project

Build this project in a ByteXL Nimbus workspace, a ready-made coding environment that opens in your browser, so nothing needs to be installed on your computer.

1. Go to [bytexl.app/nimbus](https://bytexl.app/nimbus).
2. Click **Create new workspace**.

![The Nimbus dashboard with the Create new workspace button highlighted](https://s3.ap-south-1.amazonaws.com/static.bytexl.app/uploads/44sjn9mdv/content/nimbus-python/01_create_new_workspace.png)

3. In the template window, type **Django** in the search box, click the **Django** card, then click **Next**.

![Search for Django, select the Django card and click Next](images/nimbus-django-pick-template.png)

4. Enter a workspace name, for example `product-crud-api`, and click **Launch Workspace**.

![Enter a workspace name and launch the Django workspace](images/nimbus-django-launch.png)

5. Wait for the workspace to open. The editor is on the left and the terminal is at the bottom. Run the project commands from the terminal and edit your files in the editor.
