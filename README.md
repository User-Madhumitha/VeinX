# VeinX

VeinX is a Streamlit presentation mockup for an AI-assisted varicose vein screening concept and a simulated wearable compression support system.

## Run locally

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Prototype scope

- Image upload runs basic image-capture checks (resolution, brightness, and edge detail); no AI model analyzes veins or produces a medical assessment.
- The compression band controls and monitoring chart are simulations; no device is connected.
- History includes fictional sample data and image metadata saved only in the current Streamlit session. Uploaded images and symptom check-ins are not written to disk.
- The symptom journal tracks user-entered ratings in the current session and can be exported as CSV.
- Daily Routine creates a preference-based plan, supports check-off progress, and reads it aloud with browser speech synthesis. Its rule-based demo is not a connected AI model.
- The sidebar template picker switches between VeinX Signature, Clinical Minimal, and Midnight Focus styles.
- This prototype is not a diagnosis or medical advice. Users with concerns should consult a qualified healthcare professional.
