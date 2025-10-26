TESPy Heat Pump Simulation

This code simulates a heat pump cycle using the TESPy (Thermal Engineering Systems in Python) library. The simulation calculates the system's performance metrics, such as Coefficient of Performance (COP) and compressor power, over a series of varying heat demands defined in an external Excel file.

The code is derived from the tutorials of TESPy's official documentation found here: https://tespy.readthedocs.io/en/main/basics/intro.html

⚙️ Prerequisites

You must have the following Python libraries installed:

tespy

pandas

matplotlib

openpyxl (Required for pandas to read .xlsx files)

You can install these dependencies using pip:

pip install tespy pandas matplotlib openpyxl


📂 Project Structure

The project is organized into three Python files to separate concerns:


main.py

Execution Script. Loads data, creates an instance of HeatPumpModeler, runs the simulation loop, prints the results, and calls the plotting function. This is the file you execute.

hp_modeler.py

Core Logic Class. Contains the HeatPumpModeler class, which handles all TESPy-related tasks: defining the Network, creating components, setting connections and boundary conditions, and executing the solve loop.

plotter.py

Utility Functions. Contains the generic plots function for generating and saving the output charts using matplotlib.

🚀 Usage

1. Data Setup

The simulation requires an Excel file named HP_case_data.xlsx in the root directory of the project. This file must contain two sheets:

Heat sink: Must contain the columns Energy[kWh] (the condenser heat duty for each timestep) and start measurement (time data for plotting the x-axis).

Heat source: Used by the original script's data loading, though the main loop only uses data from the Heat sink sheet.

2. Running the Simulation

Execute the main.py script from your terminal:

python main.py


3. Output

The script will:

Generate and display four plots (and save them as PNG files in the root directory):

COP_vs_time.png

Cpower_vs_time.png

HRcondenser_vs_time.png

HRevaporator_vs_time.png

📝 Key Model Specifications

The TESPy network models a simple vapor-compression heat pump cycle with R134a as the working fluid, constrained by the following fixed parameters for the design case:

Condenser Outlet (Connection 4): Condensation Temperature = 80 , x = 0 (Saturated liquid)

Evaporator Outlet (Connection 2): Evaporation Temperature = 20 , x = 1 (Saturated vapor)

Compressor: Isentropic Efficiency = 0.85

Condenser/Evaporator: Pressure ratio = 1 

