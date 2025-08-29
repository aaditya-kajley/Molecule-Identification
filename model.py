import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from tensorflow import keras
from tensorflow.keras import layers

def train_cnn_from_directory(dataset_dir):
    spectra = []
    labels = []

    for molecule_dir in os.listdir(dataset_dir):
        molecule_path = os.path.join(dataset_dir, molecule_dir)
        if os.path.isdir(molecule_path):
            for csv_file in os.listdir(molecule_path):
                if csv_file.endswith('.csv'):
                    csv_path = os.path.join(molecule_path, csv_file)
                    df = pd.read_csv(csv_path)

                    intensity_values = df['intensity'].values

                    if len(intensity_values) > 0:
                        spectra.append(intensity_values)
                        labels.append(molecule_dir)
                        print(f"Loaded {csv_file} from {molecule_dir}, intensity shape: {intensity_values.shape}")
                    else:
                        print(f"Warning: {csv_file} in {molecule_dir} has no intensity data.")

    print(f"Total spectra loaded: {len(spectra)}")
    print(f"Total labels loaded: {len(labels)}")

    lengths = []
    for s in spectra:
        lengths.append(len(s))
    print(f"Intensity lengths: {set(lengths)}")

    if not spectra:  # Check if spectra is empty.
        print("Error: No spectra data loaded.")
        return None, None

    spectra = np.array(spectra)
    print(spectra.shape)
    # Reshape for CNN
    spectra = spectra.reshape(spectra.shape[0], spectra.shape[1], 1)

    # Label Encoding
    label_encoder = LabelEncoder()
    encoded_labels = label_encoder.fit_transform(labels)
    num_classes = len(label_encoder.classes_)
    encoded_labels = keras.utils.to_categorical(encoded_labels, num_classes=num_classes)

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(spectra, encoded_labels, test_size=0.2, random_state=42)

    # CNN Model
    model = keras.Sequential([
        layers.Conv1D(32, 3, activation='relu', input_shape=(spectra.shape[1], 1)),
        layers.MaxPooling1D(2),
        layers.Conv1D(64, 3, activation='relu'),
        layers.MaxPooling1D(2),
        layers.Flatten(),
        layers.Dense(128, activation='relu'),
        layers.Dense(num_classes, activation='softmax')
    ])

    # Compile and Train
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    model.fit(X_train, y_train, epochs=50, validation_data=(X_test, y_test), batch_size=32, verbose=1)

    return model, label_encoder

# Example Usage:
dataset_directory = 'Dataset'  # Replace with your dataset directory
trained_model, label_encoder = train_cnn_from_directory(dataset_directory)

# Example Prediction (from the same directory structure)
example_molecule_dir = os.path.join(dataset_directory, os.listdir(dataset_directory)[0]) #get the first molecule directory
example_csv_file = os.path.join(example_molecule_dir, os.listdir(example_molecule_dir)[0]) #get the first csv file from the molecule directory.
example_df = pd.read_csv(example_csv_file)
example_spectrum = example_df['Intensity'].values.reshape(1, len(example_df['Intensity']), 1)
prediction = trained_model.predict(example_spectrum)
predicted_class = np.argmax(prediction)
predicted_molecule = label_encoder.inverse_transform([predicted_class])[0]

print(f"Predicted Molecule: {predicted_molecule}")