# Simple Offline Spanish Speech Recognition Project

This repository contains a simple, offline speech recognition application that visually responds to spoken Spanish words by changing the background color of a window.

## Features

* **Offline Operation:** The application utilizes an offline speech recognition library, eliminating the need for an internet connection.
* **Spanish Language Support:** It is specifically designed to recognize spoken words and phrases in Spanish.
* **Dynamic UI:** The background color of a simple graphical user interface (GUI) window changes dynamically based on the recognized speech.
* **Customizable Mappings:** The project includes a predefined mapping of words to colors, which can be easily customized.

### How It Works

1. **Setup:** The application initializes an offline speech recognition engine with a pre-trained Spanish language model.
2. **Listening:** It continuously listens for audio input from the user's microphone.
3. **Recognition:** When speech is detected, the engine processes the audio to identify the spoken words.
4. **Color Change:** The recognized text is matched against a predefined dictionary. If a match is found, the GUI window's background color is updated accordingly.

#### Word-Color Mappings (Example)

| Spoken Word | Color |
| :--- | :--- |
| `rojo` | Red |
| `azul` | Blue |
| `verde` | Green |
| `amarillo` | Yellow |
| `blanco` | White |
| `negro` | Black |

#### Technical Stack (Conceptual)

This project can be implemented using Python and the following libraries:

* `SpeechRecognition`: A Python library that supports various speech recognition engines.
* `Pocketsphinx`: An open-source, offline speech recognition engine with support for Spanish.
* `Tkinter` or `PyQt`: Libraries for creating the graphical user interface.

#### Potential Enhancements

* Expand the vocabulary to include more words and corresponding actions.
* Implement more advanced Natural Language Processing (NLP) for complex commands.
* Add visual feedback, such as displaying the recognized text on the screen.
* Develop a user interface for customizing word-color mappings.
