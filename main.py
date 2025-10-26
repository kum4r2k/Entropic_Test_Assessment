from hp_modeler import HeatPumpModeler
from plots import plots
import pandas as pd
# Assuming HP_case_data.xlsx is in the same directory

# --- Data Loading ---
file_path = 'HP_case_data.xlsx'
# df is loaded but not used in the original loop, so we keep the load for completeness
df = pd.read_excel(file_path, sheet_name='Heat source') 
df2 = pd.read_excel(file_path, sheet_name='Heat sink')

energy_list = df2['Energy[kWh]'].tolist()


# --- Model Execution ---
# 1. Create the model instance
hp_model = HeatPumpModeler(fluid='R134a')

# 2. Run the simulation and get the time data
time_data = hp_model.run_simulation(energy_list, df2)


# --- Output and Plotting ---


# Plotting using the imported plots function
plots(time_data, hp_model.cop, 
      x_label='Time', y_label='COP', 
      title='COP vs Time', legend='COP over time', 
      save_path='COP_vs_time.png', show=True)
      
plots(time_data, hp_model.compressor_power, 
      x_label='Time', y_label='Compressor Power [kW]', 
      title='Compressor Power vs Time', legend='Compressor Power over time', 
      save_path='Cpower_vs_time.png', show=True)
      
plots(time_data, hp_model.heat_rate_condenser, 
      x_label='Time', y_label='Heat Rate Condenser [kWh/s]', 
      title='Heat Rate Condenser vs Time', legend='Heat Rate Condenser over time', 
      save_path='HRcondenser_vs_time.png', show=True)
      
plots(time_data, hp_model.heat_rate_evaporator, 
      x_label='Time', y_label='Heat Rate Evaporator [kWh/s]', 
      title='Heat Rate Evaporator vs Time', legend='Heat Rate Evaporator over time', 
      save_path='HRevaporator_vs_time.png', show=True)