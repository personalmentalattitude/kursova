# Radio Link Budget Calculator

A desktop application for calculating the energy budget of wireless radio links.
The program helps estimate signal losses, received signal power, noise level, signal-to-noise ratio, and communication reliability.

The project is written in Python and uses Tkinter for the graphical user interface. Matplotlib is used for graph plotting.

## What The Program Does

Radio Link Budget Calculator can:

* calculate free space signal loss;
* calculate EIRP (Effective Isotropic Radiated Power);
* determine received signal power;
* calculate thermal noise and SNR;
* estimate link margin and communication quality;
* calculate parabolic antenna gain;
* build signal loss graphs depending on distance;
* save calculation reports to TXT files.

## Why It Is Useful

Wireless communication systems require accurate calculations to ensure stable signal transmission.
This application provides a simple way to analyze radio link parameters and study how different factors affect communication quality.

It is useful for:

* studying wireless communication basics;
* analyzing radio link performance;
* coursework and laboratory projects;
* demonstrating signal propagation calculations;
* learning Python GUI development.

## How It Works

The application takes these input values:

* distance between transmitter and receiver;
* signal frequency;
* transmitter power;
* transmitter antenna gain;
* receiver antenna gain;
* cable and additional losses;
* receiver sensitivity;
* bandwidth;
* noise figure.

The program then calculates:

* free space loss;
* EIRP;
* received signal level;
* thermal noise;
* signal-to-noise ratio (SNR);
* link margin.

## Main Formulas

```text id="xtgx6w"
Lfs = 32.44 + 20log(d) + 20log(f)

EIRP = Ptx + Gtx - Ltx

Prx = EIRP + Grx - Lfs - Lrx - Ladd

M = Prx - S

N = -174 + 10log(B) + NF

SNR = Prx - N
```

## Installation

Requirements:

* Python 3.10 or newer
* Tkinter
* Matplotlib

Install dependencies:

```bash id="o5v59m"
pip install matplotlib
```

## Running The App

Start the program with:

```bash id="qjjd49"
python kursova.py
```

## Output

Depending on the selected action, the application can show:

* radio link calculation results;
* signal loss graph;
* antenna gain calculation;
* communication quality estimation;
* exported TXT reports.

## Project Structure

```text id="drqu0m"
kursova.py          Main application source code
README.md           Project documentation
```

## A Nice Detail

The project combines mathematical calculations, graphical interface design, and wireless communication theory in one application.
It demonstrates how Python can be used to create engineering tools for radio communication analysis.

## License

No license file is included yet.
