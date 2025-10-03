# Text Encoding/Decoding Program

A Python program that encodes and decodes text messages using a custom algorithm with random character manipulation.

## 📋 Description

This program provides a simple yet effective way to encode and decode text messages. It uses a combination of random character insertion and string manipulation to transform text, making it unreadable without the proper decoding mechanism.

## 🚀 Features

- **Text Encoding**: Converts plain text to encoded format
- **Text Decoding**: Reverses encoded text back to original
- **Smart Word Processing**: Handles words of different lengths differently
- **Random Character Generation**: Uses random ASCII characters for enhanced obfuscation
- **User-Friendly Interface**: Simple command-line interface

## 🔧 How It Works

### Encoding Algorithm:
- **For words with 3 or more characters**:
  - Adds 3 random characters at the beginning
  - Adds 3 random characters at the end  
  - Moves the first character to the end
- **For shorter words (1-2 characters)**:
  - Simply reverses the string

### Decoding Algorithm:
- **For encoded words (9+ characters)**:
  - Removes first 3 and last 3 characters
  - Moves the last character to the front
- **For shorter words**:
  - Reverses the string

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/Python-Code.git
cd Python-Code/Encoding_Decoding
