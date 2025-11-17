# Contents of /bone-fracture-detection/bone-fracture-detection/src/main.py

import sys
from interface.web_app import create_app

def main():
    app = create_app()
    app.run(debug=True)

if __name__ == "__main__":
    main()