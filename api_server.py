import json
from flask import Flask, request, jsonify
import numpy as np
import pandas as pd

app = Flask(__name__)

# Custom JSON Encoder to fix the numpy.int64 / float64 serialization bug
class CustomJSONEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (np.integer, np.int64)):
            return int(obj)
        if isinstance(obj, (np.floating, np.float64)):
            return float(obj)
        if isinstance(obj, np.ndarray):
            return obj.tolist()
        return super(CustomJSONEncoder, self).default(obj)

@app.route('/execute', methods=['POST'])
def execute_code():
    try:
        # Get data and python script from n8n request
        payload = request.get_json()
        raw_data = payload.get('data', [])
        ai_generated_code = payload.get('code', '')

        # Convert raw sheet data into Pandas DataFrame for the sandbox
        df = pd.DataFrame(raw_data)

        # Isolated local context for execution sandbox
        local_context = {'df': df, 'pd': pd, 'np': np, 'result': None}

        # Securely execute the dynamic AI-generated Python code
        exec(ai_generated_code, {}, local_context)

        # Fetch the processed outcome from the context
        output_data = local_context.get('result')

        # Serialize using the Custom Encoder to prevent runtime crashes
        serialized_output = json.dumps(output_data, cls=CustomJSONEncoder)
        final_response = json.loads(serialized_output)

        return jsonify({
            "status": "success",
            "insights": final_response
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == '__main__':
    # Running the production server on port 5000
    app.run(host='0.0.0.0', port=5000, debug=False)