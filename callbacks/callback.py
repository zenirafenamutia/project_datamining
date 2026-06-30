from dash import Input, Output, State, html
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

from models.train_model import TrainModel


def register_callbacks(app):

    # ==========================
    # UPDATE DASHBOARD
    # ==========================

    @app.callback(
        Output("accuracy", "children"),
        Output("precision", "children"),
        Output("recall", "children"),
        Output("f1", "children"),
        Output("pie-chart", "figure"),
        Output("confusion-matrix", "figure"),
        Output("feature-chart", "figure"),
        Output("heatmap", "figure"),
        Output("model-comparison", "figure"),

        Input("model-dropdown", "value")
    )
    def update_dashboard(model_name):

        tm = TrainModel()

        hasil = tm.train(model_name)

        df = tm.get_dataset()

        # ==========================
        # KPI
        # ==========================

        accuracy = f"{hasil['accuracy']*100:.2f}%"
        precision = f"{hasil['precision']*100:.2f}%"
        recall    = f"{hasil['recall']*100:.2f}%"
        f1        = f"{hasil['f1']*100:.2f}%"

        # ==========================
        # PIE CHART
        # ==========================

        pie = px.pie(
            df,
            names="Kelulusan",
            title="Distribusi Kelulusan",
            hole=0.5
        )

        # ==========================
        # CONFUSION MATRIX
        # ==========================

        cm = hasil["confusion_matrix"]

        cm_fig = px.imshow(
            cm,
            text_auto=True,
            color_continuous_scale="Blues",
            title="Confusion Matrix"
        )

        # ==========================
        # FEATURE IMPORTANCE
        # ==========================

        if hasil["feature_importance"] is not None:

            feature = go.Figure()

            feature.add_trace(

                go.Bar(

                    x=hasil["feature_importance"],

                    y=df.drop("Kelulusan", axis=1).columns,

                    orientation="h"

                )

            )

            feature.update_layout(
                title="Feature Importance"
            )

        else:

            feature = go.Figure()

            feature.update_layout(
                title="Model ini tidak memiliki Feature Importance"
            )

        # ==========================
        # HEATMAP KORELASI
        # ==========================

        corr = df.corr(numeric_only=True)

        heatmap = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale="RdBu_r",
            title="Heatmap Korelasi"
        )

        # ==========================
        # PERBANDINGAN MODEL
        # ==========================

        acc_dt  = tm.train("Decision Tree")["accuracy"]
        acc_rf  = tm.train("Random Forest")["accuracy"]
        acc_nb  = tm.train("Naive Bayes")["accuracy"]
        acc_knn = tm.train("KNN")["accuracy"]

        comparison = go.Figure()

        comparison.add_trace(

            go.Bar(

                x=[
                    "Decision Tree",
                    "Random Forest",
                    "Naive Bayes",
                    "KNN"
                ],

                y=[
                    acc_dt  * 100,
                    acc_rf  * 100,
                    acc_nb  * 100,
                    acc_knn * 100
                ],

                text=[
                    f"{acc_dt*100:.2f}%",
                    f"{acc_rf*100:.2f}%",
                    f"{acc_nb*100:.2f}%",
                    f"{acc_knn*100:.2f}%"
                ],

                textposition="outside"

            )

        )

        comparison.update_layout(

            title="Perbandingan Akurasi Algoritma",

            xaxis_title="Model",

            yaxis_title="Accuracy (%)",

            template="plotly_dark"

        )

        return (
            accuracy,
            precision,
            recall,
            f1,
            pie,
            cm_fig,
            feature,
            heatmap,
            comparison
        )

    # ==========================
    # PREDIKSI SISWA
    # ==========================

    @app.callback(
        Output("hasil-prediksi", "children"),

        Input("btn-predict", "n_clicks"),

        State("model-dropdown", "value"),

        State("tugas", "value"),
        State("uts", "value"),
        State("uas", "value"),
        State("hadir", "value"),

        prevent_initial_call=True

    )
    def prediksi(n, model, tugas, uts, uas, hadir):

        if None in [tugas, uts, uas, hadir]:

            return html.Div(

                "⚠ Semua nilai harus diisi.",

                style={
                    "color": "red",
                    "fontWeight": "bold"
                }

            )

        tm = TrainModel()

        hasil = tm.predict(
            model,
            tugas,
            uts,
            uas,
            hadir
        )

        if hasil == 1:

            warna  = "green"
            status = "✅ LULUS"

        else:

            warna  = "red"
            status = "❌ TIDAK LULUS"

        return html.Div([

            html.H3(
                status,
                style={"color": warna}
            ),

            html.Hr(),

            html.P(f"Model : {model}"),

            html.P(f"Nilai Tugas : {tugas}"),

            html.P(f"Nilai UTS : {uts}"),

            html.P(f"Nilai UAS : {uas}"),

            html.P(f"Kehadiran : {hadir}%")

        ])

    # ==========================
    # TAMPILKAN DATASET
    # ==========================

    @app.callback(
        Output("table-data", "columnDefs"),
        Output("table-data", "rowData"),
        Input("model-dropdown", "value")
    )
    def tampil_dataset(model):

        tm = TrainModel()

        df = tm.get_dataset()

        columns = [
            {
                "headerName": col,
                "field": col
            }
            for col in df.columns
        ]

        row_data = df.to_dict("records")

        return columns, row_data