{
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/GOVARDHAN9381/MLA0204-FOML/blob/main/ASSIGNMENTS/EXP1.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "aecdc047"
      },
      "source": [
        "# AIM\n",
        "To implement and demonstrate the FIND-S algorithm for finding the most specific hypothesis based on a given set of training data samples."
      ],
      "id": "aecdc047"
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "fc96e8f9"
      },
      "source": [
        "# ALGORITHM / DESCRIPTION\n",
        "FIND-S is a concept-learning algorithm that starts with the most specific hypothesis and generalizes it only as far as needed to cover each positive training example. Negative examples are ignored. The final hypothesis is the maximally specific hypothesis consistent with all positive examples.\n",
        "\n",
        "### Steps:\n",
        "1. Initialize $h$ to the most specific hypothesis: $h = \\langle 0, 0, ..., 0 \\rangle$.\n",
        "2. For each training example $x$: if $x$ is negative, ignore it.\n",
        "3. If $x$ is positive, compare each attribute value of $x$ with the corresponding value in $h$.\n",
        "4. If $h[i] = \\text{'0'}$, replace it with $x[i]$; if $h[i] \\neq x[i]$, replace $h[i]$ with $\\text{'?'}$.\n",
        "5. After all examples are processed, output $h$ as the maximally specific hypothesis."
      ],
      "id": "fc96e8f9"
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "ad37f129"
      },
      "source": [
        "# INPUT (Dataset Setup)\n",
        "We write the dataset to a CSV file named `enjoysport.csv`."
      ],
      "id": "ad37f129"
    },
    {
      "cell_type": "code",
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "8879e03b",
        "outputId": "f2c74edb-909b-424f-8e85-a79a361df4ed"
      },
      "source": [
        "import csv\n",
        "\n",
        "data = \"\"\"Sky,AirTemp,Humidity,Wind,Water,Forecast,EnjoySport\n",
        "Sunny,Warm,Normal,Strong,Warm,Same,Yes\n",
        "Sunny,Warm,High,Strong,Warm,Same,Yes\n",
        "Rainy,Cold,High,Strong,Warm,Change,No\n",
        "Sunny,Warm,High,Strong,Cool,Change,Yes\"\"\"\n",
        "\n",
        "with open(\"enjoysport.csv\", \"w\") as f:\n",
        "    f.write(data)\n",
        "\n",
        "print(\"Dataset enjoysport.csv successfully created.\")"
      ],
      "id": "8879e03b",
      "execution_count": 7,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Dataset enjoysport.csv successfully created.\n"
          ]
        }
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "6378aed5"
      },
      "source": [
        "# PROGRAM CODE"
      ],
      "id": "6378aed5"
    },
    {
      "cell_type": "code",
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "51681320",
        "outputId": "c63cf200-4df0-44ee-a092-35fe901ffa77"
      },
      "source": [
        "import csv\n",
        "\n",
        "with open(\"enjoysport.csv\") as f:\n",
        "    rows = list(csv.reader(f))\n",
        "\n",
        "header, examples = rows[0], rows[1:]\n",
        "n = len(header) - 1\n",
        "\n",
        "h = ['0'] * n\n",
        "print(\"Initial hypothesis:\", h)\n",
        "\n",
        "for i, ex in enumerate(examples, 1):\n",
        "    x, label = ex[:-1], ex[-1]\n",
        "    if label == 'Yes':\n",
        "        for j in range(n):\n",
        "            if h[j] == '0':\n",
        "                h[j] = x[j]\n",
        "            elif h[j] != x[j]:\n",
        "                h[j] = '?'\n",
        "    print(f\"After example {i} ({label}):\", h)\n",
        "\n",
        "print(\"\\nMost specific hypothesis:\", h)"
      ],
      "id": "51681320",
      "execution_count": 8,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Initial hypothesis: ['0', '0', '0', '0', '0', '0']\n",
            "After example 1 (Yes): ['Sunny', 'Warm', 'Normal', 'Strong', 'Warm', 'Same']\n",
            "After example 2 (Yes): ['Sunny', 'Warm', '?', 'Strong', 'Warm', 'Same']\n",
            "After example 3 (No): ['Sunny', 'Warm', '?', 'Strong', 'Warm', 'Same']\n",
            "After example 4 (Yes): ['Sunny', 'Warm', '?', 'Strong', '?', '?']\n",
            "\n",
            "Most specific hypothesis: ['Sunny', 'Warm', '?', 'Strong', '?', '?']\n"
          ]
        }
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "4bd38cd7"
      },
      "source": [
        "# RESULT\n",
        "The FIND-S algorithm was successfully implemented, and the maximally specific hypothesis $\\langle \\text{Sunny, Warm, ?, Strong, ?, ?} \\rangle$ was obtained for the given training dataset."
      ],
      "id": "4bd38cd7"
    }
  ],
  "metadata": {
    "colab": {
      "name": "Welcome To Colab",
      "toc_visible": true,
      "provenance": [],
      "include_colab_link": true
    },
    "kernelspec": {
      "display_name": "Python 3",
      "name": "python3"
    }
  },
  "nbformat": 4,
  "nbformat_minor": 5
}