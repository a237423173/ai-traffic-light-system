# AI-Assisted Traffic Light System

This project implements an AI-assisted traffic light system that dynamically adjusts the duration of green lights based on real-time vehicle flow. The system uses AI models for vehicle detection and sensors to gather traffic data.

## Project Structure

```
ai-traffic-light-system
├── src
│   ├── main.py            # Entry point of the application
│   ├── controller.py      # Manages traffic light logic
│   ├── ai_model.py        # AI model for vehicle detection
│   ├── sensors.py         # Simulates sensor input for vehicle detection
│   └── utils.py           # Utility functions
├── tests
│   ├── test_controller.py  # Unit tests for TrafficLightController
│   ├── test_ai_model.py    # Unit tests for AI model functions
│   └── test_sensors.py     # Unit tests for sensor simulation
├── requirements.txt        # Project dependencies
├── .gitignore              # Files to ignore in version control
└── README.md               # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd ai-traffic-light-system
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the traffic light system, execute the following command:
```
python src/main.py
```

## Testing

To run the tests, use:
```
pytest tests/
```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License.