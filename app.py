from flask import Flask, render_template, request
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def home():

    table = None

    if request.method == 'POST':

        file = request.files['file']

        if file:

            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)

            file.save(filepath)

            data = pd.read_csv(filepath, encoding='latin1')

            table = data.head(50).to_html(classes='table', index=False)

            # TOP PROTOCOL GRAPH
            if 'Protocol' in data.columns:

                protocols = data['Protocol'].value_counts().head(5)

                plt.figure(figsize=(6,4))
                protocols.plot(kind='bar')

                plt.title("Top Protocols")

                plt.tight_layout()

                plt.savefig('static/chart.png')

                plt.close()

    return render_template('index.html', table=table)

if __name__ == '__main__':
    app.run(debug=True)