from app import app

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
