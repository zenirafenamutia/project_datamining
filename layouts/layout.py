import dash_ag_grid as dag
from dash import html, dcc
import dash_bootstrap_components as dbc


# ==========================
# KPI CARD
# ==========================

def kpi_card(title, id_value, color):

    return dbc.Card(

        dbc.CardBody([

            html.H6(title, className="text-center"),

            html.H2(
                id=id_value,
                children="0%",
                className="text-center"
            )

        ]),

        color=color,

        inverse=True

    )


# ==========================
# LAYOUT
# ==========================

def create_layout():

    return dbc.Container([

        dbc.NavbarSimple(

            brand="📚 Student Performance Analytics Dashboard",

            color="primary",

            dark=True

        ),

        html.Br(),

        dbc.Row([

            dbc.Col(
                kpi_card("Accuracy", "accuracy", "success"),
                md=3
            ),

            dbc.Col(
                kpi_card("Precision", "precision", "info"),
                md=3
            ),

            dbc.Col(
                kpi_card("Recall", "recall", "warning"),
                md=3
            ),

            dbc.Col(
                kpi_card("F1 Score", "f1", "danger"),
                md=3
            )

        ]),

        html.Br(),

        dbc.Row([

            dbc.Col([

                html.H5("Pilih Model"),

                dcc.Dropdown(

                    id="model-dropdown",

                    options=[
                        {"label": "Decision Tree", "value": "Decision Tree"},
                        {"label": "Random Forest", "value": "Random Forest"},
                        {"label": "Naive Bayes",   "value": "Naive Bayes"},
                        {"label": "KNN",           "value": "KNN"}
                    ],

                    value="Decision Tree",

                    clearable=False

                )

            ])

        ]),

        html.Br(),

        dbc.Row([

            dbc.Col(
                dcc.Graph(id="pie-chart"),
                md=6
            ),

            dbc.Col(
                dcc.Graph(id="confusion-matrix"),
                md=6
            )

        ]),

        html.Br(),

        dbc.Row([

            dbc.Col([

                dcc.Graph(id="feature-chart"),

                html.Br(),

                dcc.Graph(id="heatmap"),

                html.Br(),

                dcc.Graph(id="model-comparison")

            ])

        ]),

        html.Br(),

        dbc.Card([

            dbc.CardHeader("🤖 Prediksi Kelulusan"),

            dbc.CardBody([

                dbc.Row([

                    dbc.Col([

                        dbc.Label("Nilai Tugas"),

                        dbc.Input(id="tugas", type="number")

                    ]),

                    dbc.Col([

                        dbc.Label("Nilai UTS"),

                        dbc.Input(id="uts", type="number")

                    ])

                ]),

                html.Br(),

                dbc.Row([

                    dbc.Col([

                        dbc.Label("Nilai UAS"),

                        dbc.Input(id="uas", type="number")

                    ]),

                    dbc.Col([

                        dbc.Label("Kehadiran"),

                        dbc.Input(id="hadir", type="number")

                    ])

                ]),

                html.Br(),

                dbc.Button(
                    "🔍 Prediksi",
                    id="btn-predict",
                    color="primary",
                    className="w-100"
                ),

                html.Br(),

                html.Br(),

                html.Div(
                    id="hasil-prediksi",
                    children="Belum ada prediksi"
                )

            ])

        ]),

        html.Br(),

        dbc.Card([

            dbc.CardHeader("📂 Upload Dataset"),

            dbc.CardBody([

                dcc.Upload(

                    id="upload",

                    children=dbc.Button("Upload CSV", color="secondary"),

                    multiple=False

                )

            ])

        ]),

        html.Br(),

        dbc.Card([

            dbc.CardHeader("📋 Dataset"),

            dbc.CardBody([

                dag.AgGrid(

                    id="table-data",

                    columnDefs=[],

                    rowData=[],

                    defaultColDef={
                        "sortable":   True,
                        "filter":     True,
                        "resizable":  True
                    },

                    dashGridOptions={
                        "pagination":         True,
                        "paginationPageSize": 10
                    },

                    style={"height": "400px"}

                )

            ])

        ]),

        html.Br()

    ])