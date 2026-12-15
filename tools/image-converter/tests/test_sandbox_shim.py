"""The shim must behave like real FastAPI for everything the lessons demonstrate.

Every expected value here was taken from a run against the real framework, so a change
that makes the shim diverge from FastAPI fails these tests.
"""

import importlib.util
import sys
import unittest
from pathlib import Path
from typing import Annotated

SANDBOX = Path(__file__).parents[1] / "sandbox"
SHIM_MODULES = ("pydantic", "fastapi", "fastapi.testclient", "fastapi.encoders")
_saved: dict = {}

# The real FastAPI is installed for the server tests, so importing normally would load
# that instead of the shim. Swap the modules for the duration of this file only.
FastAPI = HTTPException = Query = status = None
TestClient = jsonable_encoder = BaseModel = Field = None


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def setUpModule():
    global FastAPI, HTTPException, Query, status, TestClient, jsonable_encoder
    global BaseModel, Field
    for name in SHIM_MODULES:
        _saved[name] = sys.modules.get(name)
    pydantic_shim = _load("pydantic", SANDBOX / "pydantic.py")
    fastapi_shim = _load("fastapi", SANDBOX / "fastapi.py")
    FastAPI, HTTPException = fastapi_shim.FastAPI, fastapi_shim.HTTPException
    Query, status = fastapi_shim.Query, fastapi_shim.status
    TestClient = sys.modules["fastapi.testclient"].TestClient
    jsonable_encoder = sys.modules["fastapi.encoders"].jsonable_encoder
    BaseModel, Field = pydantic_shim.BaseModel, pydantic_shim.Field


def tearDownModule():
    for name, module in _saved.items():
        if module is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = module


class PathParameterTests(unittest.TestCase):
    def setUp(self):
        self.app = FastAPI()
        orders = {3312: {"student": "ravi"}}

        @self.app.get("/orders/{order_id}")
        def get_order(order_id: int):
            if order_id not in orders:
                raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
            return {"id": order_id, "type": type(order_id).__name__}

        self.client = TestClient(self.app)

    def test_the_value_arrives_converted_to_the_annotated_type(self):
        self.assertEqual(self.client.get("/orders/3312").json(),
                         {"id": 3312, "type": "int"})

    def test_a_value_that_cannot_convert_is_rejected_before_the_handler(self):
        response = self.client.get("/orders/abc")

        self.assertEqual(response.status_code, 422)
        detail = response.json()["detail"][0]
        self.assertEqual(detail["loc"], ["path", "order_id"])
        self.assertEqual(detail["type"], "int_parsing")
        self.assertEqual(
            detail["msg"], "Input should be a valid integer, unable to parse string as an integer"
        )

    def test_raising_http_exception_produces_a_detail_body(self):
        response = self.client.get("/orders/9999")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"detail": "Order 9999 not found"})


class RouteOrderTests(unittest.TestCase):
    def test_the_first_registered_route_wins(self):
        app = FastAPI()

        @app.get("/orders/latest")
        def latest():
            return {"id": 3314}

        @app.get("/orders/{order_id}")
        def one(order_id: int):
            return {"id": order_id}

        client = TestClient(app)
        self.assertEqual(client.get("/orders/latest").json(), {"id": 3314})
        self.assertEqual(client.get("/orders/3312").json(), {"id": 3312})

    def test_declaring_the_variable_route_first_shadows_the_fixed_one(self):
        app = FastAPI()

        @app.get("/orders/{order_id}")
        def one(order_id: int):
            return {"id": order_id}

        @app.get("/orders/latest")
        def latest():
            return {"id": 3314}

        self.assertEqual(TestClient(app).get("/orders/latest").status_code, 422)


class QueryParameterTests(unittest.TestCase):
    def setUp(self):
        app = FastAPI()

        @app.get("/orders")
        def listing(date: str, limit: Annotated[int, Query(ge=1, le=50)] = 20,
                    unpaid: bool = False):
            return {"date": date, "limit": limit, "unpaid": unpaid}

        self.client = TestClient(app)

    def test_defaults_apply_when_the_caller_omits_them(self):
        self.assertEqual(self.client.get("/orders?date=2026-08-19").json(),
                         {"date": "2026-08-19", "limit": 20, "unpaid": False})

    def test_boolean_spellings_the_framework_accepts(self):
        for spelling in ("1", "true", "yes", "on"):
            with self.subTest(spelling=spelling):
                response = self.client.get(f"/orders?date=x&unpaid={spelling}")
                self.assertIs(response.json()["unpaid"], True)

    def test_a_missing_required_parameter_is_located_in_the_query(self):
        response = self.client.get("/orders")

        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json()["detail"][0]["loc"], ["query", "date"])
        self.assertEqual(response.json()["detail"][0]["msg"], "Field required")

    def test_a_value_above_the_declared_ceiling_is_rejected(self):
        response = self.client.get("/orders?date=x&limit=500")

        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json()["detail"][0]["msg"],
                         "Input should be less than or equal to 50")

    def test_repeated_names_collect_into_a_list(self):
        app = FastAPI()

        @app.get("/dishes")
        def dishes(tag: Annotated[list[str], Query()] = []):
            return {"tags": tag, "count": len(tag)}

        self.assertEqual(TestClient(app).get("/dishes?tag=veg&tag=jain").json(),
                         {"tags": ["veg", "jain"], "count": 2})


class RequestBodyTests(unittest.TestCase):
    def setUp(self):
        app = FastAPI()

        class OrderIn(BaseModel):
            dish_id: str = Field(min_length=3, max_length=40)
            quantity: int = Field(ge=1, le=3)
            note: str | None = Field(default=None, max_length=100)

        @app.post("/orders", status_code=201)
        def create(order: OrderIn):
            return {"ok": True, "quantity": order.quantity, "note": order.note}

        self.client = TestClient(app)

    def test_a_valid_body_reaches_the_handler_as_a_typed_object(self):
        response = self.client.post("/orders", json={"dish_id": "paneer-thali", "quantity": 2})

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), {"ok": True, "quantity": 2, "note": None})

    def test_a_numeric_string_is_coerced(self):
        response = self.client.post("/orders", json={"dish_id": "paneer-thali", "quantity": "2"})

        self.assertEqual(response.json()["quantity"], 2)

    def test_each_kind_of_invalid_field_reports_the_framework_message(self):
        cases = {
            ("quantity", -5): "Input should be greater than or equal to 1",
            ("quantity", 9): "Input should be less than or equal to 3",
            ("quantity", "two"): "Input should be a valid integer, unable to parse string as an integer",
            ("quantity", 4.5): "Input should be a valid integer, got a number with a fractional part",
        }
        for (field, value), message in cases.items():
            with self.subTest(value=value):
                body = {"dish_id": "paneer-thali", field: value}
                response = self.client.post("/orders", json=body)
                self.assertEqual(response.status_code, 422)
                self.assertEqual(response.json()["detail"][0]["msg"], message)

    def test_a_short_string_reports_the_length_rule(self):
        response = self.client.post("/orders", json={"dish_id": "x", "quantity": 1})

        self.assertEqual(response.json()["detail"][0]["msg"],
                         "String should have at least 3 characters")

    def test_a_missing_field_is_located_inside_the_body(self):
        response = self.client.post("/orders", json={"dish_id": "paneer-thali"})

        self.assertEqual(response.json()["detail"][0]["loc"], ["body", "quantity"])
        self.assertEqual(response.json()["detail"][0]["msg"], "Field required")

    def test_an_undeclared_field_is_ignored_rather_than_rejected(self):
        response = self.client.post(
            "/orders", json={"dish_id": "paneer-thali", "quantity": 1, "is_admin": True}
        )

        self.assertEqual(response.status_code, 201)

    def test_path_query_and_body_are_read_from_their_own_places(self):
        app = FastAPI()

        class Update(BaseModel):
            quantity: int

        @app.patch("/orders/{order_id}")
        def update(order_id: int, update: Update, notify: bool = False):
            return {"order_id": order_id, "new_quantity": update.quantity, "notify": notify}

        response = TestClient(app).patch("/orders/3312?notify=true", json={"quantity": 3})
        self.assertEqual(response.json(),
                         {"order_id": 3312, "new_quantity": 3, "notify": True})


class ResponseTests(unittest.TestCase):
    def test_a_response_model_withholds_fields_it_does_not_declare(self):
        app = FastAPI()

        class OrderOut(BaseModel):
            id: int
            status: str

        @app.get("/orders/{order_id}", response_model=OrderOut)
        def one(order_id: int):
            return {"id": order_id, "status": "preparing", "internal_cost": 74}

        self.assertEqual(TestClient(app).get("/orders/3312").json(),
                         {"id": 3312, "status": "preparing"})

    def test_a_204_carries_no_body(self):
        app = FastAPI()

        @app.delete("/dishes", status_code=status.HTTP_204_NO_CONTENT)
        def clear():
            return None

        response = TestClient(app).delete("/dishes")
        self.assertEqual(response.status_code, 204)
        self.assertEqual(response.text, "")

    def test_the_wrong_method_on_a_known_path_is_405(self):
        app = FastAPI()

        @app.get("/dishes")
        def listing():
            return []

        self.assertEqual(TestClient(app).post("/dishes", json={}).status_code, 405)

    def test_an_unhandled_error_becomes_500_when_exceptions_are_not_raised(self):
        app = FastAPI()
        prices = {"paneer-thali": 120}

        @app.get("/bill/{dish_id}")
        def bill(dish_id: str):
            return {"total": prices[dish_id]}

        client = TestClient(app, raise_server_exceptions=False)
        self.assertEqual(client.get("/bill/biryani").status_code, 500)

    def test_the_encoder_converts_dates_and_tuples(self):
        from datetime import date

        self.assertEqual(
            jsonable_encoder({"id": 3312, "placed_on": date(2026, 8, 19), "items": ("a", "b")}),
            {"id": 3312, "placed_on": "2026-08-19", "items": ["a", "b"]},
        )


class OpenApiTests(unittest.TestCase):
    def test_the_documentation_routes_exist_from_the_start(self):
        app = FastAPI()

        listed = [(sorted(r.methods), r.path, r.endpoint.__name__) for r in app.routes]
        self.assertEqual(listed, [
            (["GET", "HEAD"], "/openapi.json", "openapi"),
            (["GET", "HEAD"], "/docs", "swagger_ui_html"),
            (["GET", "HEAD"], "/docs/oauth2-redirect", "swagger_ui_redirect"),
            (["GET", "HEAD"], "/redoc", "redoc_html"),
        ])

    def test_field_constraints_reach_the_published_schema(self):
        app = FastAPI(title="Tiffin Trail API", version="1.0.0")

        class OrderIn(BaseModel):
            dish_id: str = Field(min_length=3, description="Menu id of the dish")
            quantity: int = Field(ge=1, le=3)

        @app.post("/orders", status_code=201, summary="Place an order")
        def create(order: OrderIn):
            return {"id": 3315}

        schema = app.openapi()
        self.assertEqual(schema["info"], {"title": "Tiffin Trail API", "version": "1.0.0"})
        self.assertEqual(sorted(schema["paths"]), ["/orders"])
        self.assertEqual(schema["paths"]["/orders"]["post"]["summary"], "Place an order")
        self.assertEqual(schema["components"]["schemas"]["OrderIn"]["properties"], {
            "dish_id": {"type": "string", "minLength": 3, "title": "Dish Id",
                        "description": "Menu id of the dish"},
            "quantity": {"type": "integer", "maximum": 3.0, "minimum": 1.0, "title": "Quantity"},
        })

    def test_a_declared_error_response_is_documented_beside_the_defaults(self):
        app = FastAPI()

        @app.get("/orders/{order_id}", responses={404: {"description": "No order with that id"}})
        def one(order_id: int):
            return {"id": order_id}

        responses = app.openapi()["paths"]["/orders/{order_id}"]["get"]["responses"]
        self.assertEqual(
            {code: responses[code]["description"] for code in sorted(responses)},
            {"200": "Successful Response", "404": "No order with that id",
             "422": "Validation Error"},
        )


if __name__ == "__main__":
    unittest.main()
