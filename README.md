# VLM Experimentation with Cohere API

This project runs simple **image + prompt experiments** using **Cohere multimodal (VLM/LLM) APIs**.  
Each image is assigned an ID, queried with a prompt, and the model response is stored for later analysis.  
The setup is designed to scale later to **multilingual prompts** and **batch evaluation**.

---

## 1. Requirements

- Python **3.10+** (tested with Python 3.13)
- A valid **Cohere API key**
- Git

---

## 2. Clone the Repository

```bash
git clone <[REPO_URL](https://github.com/Imsachin010/vlm_exp/)>
cd vlm_exp
````

---

## 3. Create & Activate Virtual Environment (Recommended)

### Windows (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install cohere python-dotenv pillow
```

---

## 5. Set Cohere API Key

### Option A (Recommended): `.env` file

Create a file named `.env` in the project root:

```text
COHERE_API_KEY=your_api_key_here
```

> ⚠️ Do NOT commit this file to GitHub

---

### Option B: Environment Variable

#### Windows (PowerShell – current session)

```powershell
$Env:COHERE_API_KEY="your_api_key_here"
```

#### Linux / macOS

```bash
export COHERE_API_KEY="your_api_key_here"
```

---

## 6. Project Structure

```
vlm_exp/
├── data/
│   ├── images/
│   │   └── img_001.jpg
│   └── image_metadata.json
├── prompts/
│   └── prompts_en.json
├── results/
│   └── vlm_outputs.jsonl
├── src/
│   ├── __init__.py
│   ├── image_utils.py
│   ├── cohere_client.py
│   └── experiment_runner.py
├── main.py
└── README.md


### Update Image Metadata

Edit `data/image_metadata.json`:

```json
[
  {
    "image_id": "IMG_001",
    "image_path": "data/images/img_001.jpg"
  }
]
```

### Edit Prompts

Edit `prompts/prompts_en.json`:

```json
{
  "object_description": {
    "prompt": "Describe the main objects in the image."
  }
}
```

---

## 7. Run the Experiment

From the **project root**:

```bash
python main.py
```

---

## 8. Output

Results are stored in:

```
results/vlm_outputs.jsonl
```

Each line contains:

* image ID
* prompt
* model name
* model response
* timestamp

---

## 9. Notes

* Run scripts **only from the project root**
* Image paths must exactly match filenames
* The pipeline is designed to later support:

  * multilingual prompts
  * batch evaluation
  * robustness analysis

---

## 10. Troubleshooting

* **`ModuleNotFoundError: cohere`**
  → Install dependencies inside the active virtual environment

* **`COHERE_API_KEY not set`**
  → Restart terminal or check `.env` file

* **`FileNotFoundError` for images**
  → Verify image path in `image_metadata.json`

---

## License
### MIT
For research and educational use.

## Support

If you need help using or extending this repository, feel free to reach out:

- **Author:** Imsachin010  
- **Email:** sachin.mishra@iiitb.ac.in  

Issues, suggestions, and research collaborations are welcome.


