# Vision-Based Teleoperation and Autonomous Exploration of a Planetary Rover Using ROS 2 and Gazebo

## 1. Project Overview

This project focuses on developing a simulation-based planetary rover capable of vision-based teleoperation and future autonomous exploration in a Mars-inspired environment.

The system integrates ROS 2, Gazebo Sim, Python and computer vision to demonstrate robotic mobility, human-robot interaction and sensor-based exploration.

The project follows a simulation-first approach to develop and test planetary rover capabilities before considering physical hardware implementation.

## 2. Project Objectives

- Develop a four-wheel planetary rover model.
- Create a Mars-inspired simulation environment using Gazebo.
- Establish communication between ROS 2 and Gazebo.
- Implement webcam-based hand gesture recognition.
- Control rover movement through recognized hand gestures.
- Integrate LiDAR sensing for future obstacle detection.
- Develop autonomous navigation and exploration capabilities.

## 3. Technologies Used

| Technology | Application |
|---|---|
| ROS 2 | Robot communication and control |
| Gazebo Sim 10 | 3D robotic simulation |
| Python | Control and computer vision |
| OpenCV | Webcam processing |
| MediaPipe | Hand tracking and gesture recognition |
| SDF | Rover and environment modelling |
| Ubuntu / WSL2 | Development environment |

## 4. System Architecture

The project consists of the following modules:

1. **Simulation Environment:** Mars-inspired terrain and environmental physics in Gazebo.
2. **Rover Model:** Four-wheel rover with differential-drive control.
3. **Vision Module:** Webcam-based hand tracking using MediaPipe.
4. **Gesture Controller:** Converts recognized hand gestures into velocity commands.
5. **ROS 2–Gazebo Communication:** Transfers movement commands to the simulated rover.
6. **Sensor Module:** GPU LiDAR integrated into the rover model, with obstacle-processing functionality planned.

## 5. Implemented Features

- Custom Mars-inspired simulation world.
- Four-wheel planetary rover model.
- ROS 2 and Gazebo integration.
- Differential-drive movement control.
- Webcam-based hand tracking.
- Gesture-based rover teleoperation.
- Retention of the last recognized gesture when no hand or an unknown gesture is detected.
- GPU LiDAR sensor configured in the rover model.

## 6. Gesture Control

| Hand Gesture | Rover Action |
|---|---|
| Open palm | Forward |
| Closed fist | Stop |
| Thumb pointing down | Reverse |
| Index finger pointing left | Turn left |
| Index finger pointing right | Turn right |

The gesture recognition module uses MediaPipe Hand Landmarker to identify hand landmarks and classify gestures.

## 7. Project Structure

```text
planetary-rover-ros2-gazebo/
├── planetary_rover/
│   ├── planetary_rover/
│   ├── models/
│   ├── worlds/
│   ├── package.xml
│   ├── setup.py
│   └── setup.cfg
├── vision/
│   ├── gesture_rover.py
│   ├── hand_detection.py
│   ├── hand_landmarker.task
│   └── requirements.txt
├── docs/
│   └── Planetary_Rover_Project_Synopsis.pdf
├── screenshots/
├── README.md
└── .gitignore
omal@KOMAL:~/planetary-rover-github$ cd ~/planetary-rover-github
komal@KOMAL:~/planetary-rover-github$
komal@KOMAL:~/planetary-rover-github$ cat > README.md <<'EOF'
# Vision-Based Teleoperation and Autonomous Exploration of a Planetary Rover Using ROS 2 and Gazebo

## 1. Project Overview

This project focuses on developing a simulation-based planetary rover capable of vision-based teleoperation and future autonomous exploration in a Mars-inspired environment.

The system integrates ROS 2, Gazebo Sim, Python and computer vision to demonstrate robotic mobility, human-robot interaction and sensor-based exploration.

The project follows a simulation-first approach to develop and test planetary rover capabilities before considering physical hardware implementation.

## 2. Project Objectives

- Develop a four-wheel planetary rover model.
- Create a Mars-inspired simulation environment using Gazebo.
- Establish communication between ROS 2 and Gazebo.
- Implement webcam-based hand gesture recognition.
- Control rover movement through recognized hand gestures.
- Integrate LiDAR sensing for future obstacle detection.
- Develop autonomous navigation and exploration capabilities.

## 3. Technologies Used

| Technology | Application |
|---|---|
| ROS 2 | Robot communication and control |
| Gazebo Sim 10 | 3D robotic simulation |
| Python | Control and computer vision |
| OpenCV | Webcam processing |
| MediaPipe | Hand tracking and gesture recognition |
| SDF | Rover and environment modelling |
| Ubuntu / WSL2 | Development environment |

## 4. System Architecture

The project consists of the following modules:

1. **Simulation Environment:** Mars-inspired terrain and environmental physics in Gazebo.
2. **Rover Model:** Four-wheel rover with differential-drive control.
3. **Vision Module:** Webcam-based hand tracking using MediaPipe.
4. **Gesture Controller:** Converts recognized hand gestures into velocity commands.
5. **ROS 2–Gazebo Communication:** Transfers movement commands to the simulated rover.
6. **Sensor Module:** GPU LiDAR integrated into the rover model, with obstacle-processing functionality planned.

## 5. Implemented Features

- Custom Mars-inspired simulation world.
- Four-wheel planetary rover model.
- ROS 2 and Gazebo integration.
- Differential-drive movement control.
- Webcam-based hand tracking.
- Gesture-based rover teleoperation.
- Retention of the last recognized gesture when no hand or an unknown gesture is detected.
- GPU LiDAR sensor configured in the rover model.

## 6. Gesture Control

| Hand Gesture | Rover Action |
|---|---|
| Open palm | Forward |
| Closed fist | Stop |
| Thumb pointing down | Reverse |
| Index finger pointing left | Turn left |
| Index finger pointing right | Turn right |

The gesture recognition module uses MediaPipe Hand Landmarker to identify hand landmarks and classify gestures.

## 7. Project Structure

```text
planetary-rover-ros2-gazebo/
├── planetary_rover/
│   ├── planetary_rover/
│   ├── models/
│   ├── worlds/
│   ├── package.xml
│   ├── setup.py
│   └── setup.cfg
├── vision/
│   ├── gesture_rover.py
│   ├── hand_detection.py
│   ├── hand_landmarker.task
│   └── requirements.txt
├── docs/
│   └── Planetary_Rover_Project_Synopsis.pdf
├── screenshots/
├── README.md
└── .gitignore
>omal@KOMAL:~/planetary-rover-github$ cd ~/planetary-rover-github
komal@KOMAL:~/planetary-rover-github$
komal@KOMAL:~/planetary-rover-github$ cat > README.md <<'EOF'
# Vision-Based Teleoperation and Autonomous Exploration of a Planetary Rover Using ROS 2 and Gazebo

## 1. Project Overview

This project focuses on developing a simulation-based planetary rover capable of vision-based teleoperation and future autonomous exploration in a Mars-inspired environment.

The system integrates ROS 2, Gazebo Sim, Python and computer vision to demonstrate robotic mobility, human-robot interaction and sensor-based exploration.

The project follows a simulation-first approach to develop and test planetary rover capabilities before considering physical hardware implementation.

## 2. Project Objectives

- Develop a four-wheel planetary rover model.
- Create a Mars-inspired simulation environment using Gazebo.
- Establish communication between ROS 2 and Gazebo.
- Implement webcam-based hand gesture recognition.
- Control rover movement through recognized hand gestures.
- Integrate LiDAR sensing for future obstacle detection.
- Develop autonomous navigation and exploration capabilities.

## 3. Technologies Used

| Technology | Application |
|---|---|
| ROS 2 | Robot communication and control |
| Gazebo Sim 10 | 3D robotic simulation |
| Python | Control and computer vision |
| OpenCV | Webcam processing |
| MediaPipe | Hand tracking and gesture recognition |
| SDF | Rover and environment modelling |
| Ubuntu / WSL2 | Development environment |

## 4. System Architecture

The project consists of the following modules:

1. **Simulation Environment:** Mars-inspired terrain and environmental physics in Gazebo.
2. **Rover Model:** Four-wheel rover with differential-drive control.
3. **Vision Module:** Webcam-based hand tracking using MediaPipe.
4. **Gesture Controller:** Converts recognized hand gestures into velocity commands.
5. **ROS 2–Gazebo Communication:** Transfers movement commands to the simulated rover.
6. **Sensor Module:** GPU LiDAR integrated into the rover model, with obstacle-processing functionality planned.

## 5. Implemented Features

- Custom Mars-inspired simulation world.
- Four-wheel planetary rover model.
- ROS 2 and Gazebo integration.
- Differential-drive movement control.
- Webcam-based hand tracking.
- Gesture-based rover teleoperation.
- Retention of the last recognized gesture when no hand or an unknown gesture is detected.
- GPU LiDAR sensor configured in the rover model.

## 6. Gesture Control

| Hand Gesture | Rover Action |
|---|---|
| Open palm | Forward |
| Closed fist | Stop |
| Thumb pointing down | Reverse |
| Index finger pointing left | Turn left |
| Index finger pointing right | Turn right |

The gesture recognition module uses MediaPipe Hand Landmarker to identify hand landmarks and classify gestures.

## 7. Project Structure

```text
planetary-rover-ros2-gazebo/
├── planetary_rover/
│   ├── planetary_rover/
│   ├── models/
│   ├── worlds/
│   ├── package.xml
│   ├── setup.py
│   └── setup.cfg
├── vision/
│   ├── gesture_rover.py
│   ├── hand_detection.py
│   ├── hand_landmarker.task
│   └── requirements.txt
├── docs/
│   └── Planetary_Rover_Project_Synopsis.pdf
├── screenshots/
├── README.md
└── .gitignore
>omal@KOMAL:~/planetary-rover-github$ cd ~/planetary-rover-github
komal@KOMAL:~/planetary-rover-github$
komal@KOMAL:~/planetary-rover-github$ cat > README.md <<'EOF'
# Vision-Based Teleoperation and Autonomous Exploration of a Planetary Rover Using ROS 2 and Gazebo

## 1. Project Overview

This project focuses on developing a simulation-based planetary rover capable of vision-based teleoperation and future autonomous exploration in a Mars-inspired environment.

The system integrates ROS 2, Gazebo Sim, Python and computer vision to demonstrate robotic mobility, human-robot interaction and sensor-based exploration.

The project follows a simulation-first approach to develop and test planetary rover capabilities before considering physical hardware implementation.

## 2. Project Objectives

- Develop a four-wheel planetary rover model.
- Create a Mars-inspired simulation environment using Gazebo.
- Establish communication between ROS 2 and Gazebo.
- Implement webcam-based hand gesture recognition.
- Control rover movement through recognized hand gestures.
- Integrate LiDAR sensing for future obstacle detection.
- Develop autonomous navigation and exploration capabilities.

## 3. Technologies Used

| Technology | Application |
|---|---|
| ROS 2 | Robot communication and control |
| Gazebo Sim 10 | 3D robotic simulation |
| Python | Control and computer vision |
| OpenCV | Webcam processing |
| MediaPipe | Hand tracking and gesture recognition |
| SDF | Rover and environment modelling |
| Ubuntu / WSL2 | Development environment |

## 4. System Architecture

The project consists of the following modules:

1. **Simulation Environment:** Mars-inspired terrain and environmental physics in Gazebo.
2. **Rover Model:** Four-wheel rover with differential-drive control.
3. **Vision Module:** Webcam-based hand tracking using MediaPipe.
4. **Gesture Controller:** Converts recognized hand gestures into velocity commands.
5. **ROS 2–Gazebo Communication:** Transfers movement commands to the simulated rover.
6. **Sensor Module:** GPU LiDAR integrated into the rover model, with obstacle-processing functionality planned.

## 5. Implemented Features

- Custom Mars-inspired simulation world.
- Four-wheel planetary rover model.
- ROS 2 and Gazebo integration.
- Differential-drive movement control.
- Webcam-based hand tracking.
- Gesture-based rover teleoperation.
- Retention of the last recognized gesture when no hand or an unknown gesture is detected.
- GPU LiDAR sensor configured in the rover model.

## 6. Gesture Control

| Hand Gesture | Rover Action |
|---|---|
| Open palm | Forward |
| Closed fist | Stop |
| Thumb pointing down | Reverse |
| Index finger pointing left | Turn left |
| Index finger pointing right | Turn right |

The gesture recognition module uses MediaPipe Hand Landmarker to identify hand landmarks and classify gestures.

## 7. Project Structure

```text
planetary-rover-ros2-gazebo/
├── planetary_rover/
│   ├── planetary_rover/
│   ├── models/
│   ├── worlds/
│   ├── package.xml
│   ├── setup.py
│   └── setup.cfg
├── vision/
│   ├── gesture_rover.py
│   ├── hand_detection.py
│   ├── hand_landmarker.task
│   └── requirements.txt
├── docs/
│   └── Planetary_Rover_Project_Synopsis.pdf
├── screenshots/
├── README.md
└── .gitignore
>omal@KOMAL:~/planetary-rover-github$ cd ~/planetary-rover-github
komal@KOMAL:~/planetary-rover-github$
komal@KOMAL:~/planetary-rover-github$ cat > README.md <<'EOF'
# Vision-Based Teleoperation and Autonomous Exploration of a Planetary Rover Using ROS 2 and Gazebo

## 1. Project Overview

This project focuses on developing a simulation-based planetary rover capable of vision-based teleoperation and future autonomous exploration in a Mars-inspired environment.

The system integrates ROS 2, Gazebo Sim, Python and computer vision to demonstrate robotic mobility, human-robot interaction and sensor-based exploration.

The project follows a simulation-first approach to develop and test planetary rover capabilities before considering physical hardware implementation.

## 2. Project Objectives

- Develop a four-wheel planetary rover model.
- Create a Mars-inspired simulation environment using Gazebo.
- Establish communication between ROS 2 and Gazebo.
- Implement webcam-based hand gesture recognition.
- Control rover movement through recognized hand gestures.
- Integrate LiDAR sensing for future obstacle detection.
- Develop autonomous navigation and exploration capabilities.

## 3. Technologies Used

| Technology | Application |
|---|---|
| ROS 2 | Robot communication and control |
| Gazebo Sim 10 | 3D robotic simulation |
| Python | Control and computer vision |
| OpenCV | Webcam processing |
| MediaPipe | Hand tracking and gesture recognition |
| SDF | Rover and environment modelling |
| Ubuntu / WSL2 | Development environment |

## 4. System Architecture

The project consists of the following modules:

1. **Simulation Environment:** Mars-inspired terrain and environmental physics in Gazebo.
2. **Rover Model:** Four-wheel rover with differential-drive control.
3. **Vision Module:** Webcam-based hand tracking using MediaPipe.
4. **Gesture Controller:** Converts recognized hand gestures into velocity commands.
5. **ROS 2–Gazebo Communication:** Transfers movement commands to the simulated rover.
6. **Sensor Module:** GPU LiDAR integrated into the rover model, with obstacle-processing functionality planned.

## 5. Implemented Features

- Custom Mars-inspired simulation world.
- Four-wheel planetary rover model.
- ROS 2 and Gazebo integration.
- Differential-drive movement control.
- Webcam-based hand tracking.
- Gesture-based rover teleoperation.
- Retention of the last recognized gesture when no hand or an unknown gesture is detected.
- GPU LiDAR sensor configured in the rover model.

## 6. Gesture Control

| Hand Gesture | Rover Action |
|---|---|
| Open palm | Forward |
| Closed fist | Stop |
| Thumb pointing down | Reverse |
| Index finger pointing left | Turn left |
| Index finger pointing right | Turn right |

The gesture recognition module uses MediaPipe Hand Landmarker to identify hand landmarks and classify gestures.

## 7. Project Structure

```text
planetary-rover-ros2-gazebo/
├── planetary_rover/
│   ├── planetary_rover/
│   ├── models/
│   ├── worlds/
│   ├── package.xml
│   ├── setup.py
│   └── setup.cfg
├── vision/
│   ├── gesture_rover.py
│   ├── hand_detection.py
│   ├── hand_landmarker.task
│   └── requirements.txt
├── docs/
│   └── Planetary_Rover_Project_Synopsis.pdf
├── screenshots/
├── README.md
└── .gitignore
>EOF

