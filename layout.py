import panel as pn

pn.extension()

# Row layout
# app = pn.Row(
#     "Row Layout",
#     pn.widgets.Button(name="A", button_type="primary"),
#     pn.widgets.Button(name="B", button_type="success"),
#     pn.widgets.Button(name="C", button_type="warning"),
# )

#Multi-tab layout
# app = pn.Tabs(
#     ("Home", pn.Column(
#         "Welcome to the Home tab!",
#         pn.widgets.Button(name="Click Me", button_type="primary")
#     )),
#     ("Settings", pn.Row(
#         "Settings HERE!!!",
#         pn.widgets.Toggle(name="Dark Mode", button_type="success")
#     ))
# )

#Multi-card organization
card1 = pn.Card(
    pn.Column(
        "Product A",
        "Price: $29.99",
        pn.widgets.Button(name="Buy Now", button_type="primary")
    ),
    title="Product A",
)
card2 = pn.Card(
    pn.Column(
        "Product B",
        "Price: $299.99",
        pn.widgets.Button(name="Buy Now", button_type="primary")
    ),
    title="Product B",
)

#GridBox with cards
grid = pn.GridBox(
    card1,
    card2,
    ncols=2,
)

app = pn.Column(
    "Product Dashboard",
    grid
)


app.servable()
    
    