from dash import Dash, html, dcc, callback, Output, Input
import plotly.express as px
import pandas as pd
import dash_ag_grid as dag
from config import MEASUREMENT_DATES

df = pd.read_csv("logs/network_metrics.csv")

df['time'] = pd.to_datetime(df['time'])

september_df = df[df['time'].dt.date == pd.Timestamp(MEASUREMENT_DATES[1]).date()]

app = Dash()

app.layout = [
    html.H1(children='Starlink network metrics', style={'textAlign':'center'}),
    dcc.RadioItems(options=['throughput_mbps', 'rtt_ms', 'jitter_ms', 'lost_packets'], value='throughput_mbps', id='radio-items-selection'),
    dag.AgGrid(
        rowData=september_df.to_dict('records'),
        columnDefs=[{"field": i} for i in september_df.columns]
    ),
    dcc.Graph(figure={}, id='graph-content')
]

@callback(
    Output('graph-content', 'figure'),
    Input('radio-items-selection', 'value')
)
def update_graph(value):
    figure = px.line(september_df, x='time', y=value)
    return figure

if __name__ == '__main__':
    app.run(debug=True)
