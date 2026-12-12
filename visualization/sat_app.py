from dash import Dash, html, dcc, callback, Output, Input
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px

sat_df = pd.read_csv('logs/satellite_metrics.csv')

app = Dash()

app.layout = [
    html.H1(children="Evolution of satellite deployments (09/2026-10/2026)"),
    dcc.RadioItems(options=['current_month_satellites_deployments', 'diff_since_last_measurement'], value='current_month_satellites_deployments', id='controls-and-radio-items'),
    dag.AgGrid(
        rowData=sat_df.to_dict('records'),
        columnDefs=[{"field": i} for i in sat_df.columns]
    ),
    dcc.Graph(figure={}, id='controls-and-graph')
]

@callback(
    Output(component_id='controls-and-graph', component_property='figure'),
    Input(component_id='controls-and-radio-items', component_property='value')
)
def update_graph(value):
    fig = px.bar(sat_df, x='time', y=value, color='total_satellites_deployments',title='Satellite Deployments Dashboard')
    return fig



if __name__ == '__main__':
    app.run(debug=True)