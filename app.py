from dash import Dash, html
import dash

app = Dash(__name__, use_pages=True, suppress_callback_exceptions=True)
app.title = "Dashboard Maroc"
app.layout = html.Div([
    dash.page_container
])

if __name__ == "__main__":
    app.run(debug=True)
