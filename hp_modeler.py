# hp_modeler.py

from tespy.networks import Network
from tespy.components import (
    CycleCloser, Compressor, Valve, SimpleHeatExchanger
)
from tespy.connections import Connection
import pandas as pd


class HeatPumpModeler:
    """
    Encapsulates the TESPy network, components, and simulation logic 
    for the heat pump system.
    """

    def __init__(self, fluid='R134a'):
        """Initializes the network and components."""
        self.fluid = fluid
        self.heat_pump = Network(fluids=[fluid])
        self.setup_units()
        self.create_components()
        self.create_connections()
        self.parametrize_components()
        
        # Lists to store results
        self.cop = []
        self.compressor_power = []
        self.heat_rate_condenser = []
        self.heat_rate_evaporator = []

    def setup_units(self):
        """Sets the global unit system for the network."""
        self.heat_pump.units.set_defaults(
            temperature="degC", pressure="bar", enthalpy="kJ/kg", 
            heat="kW", power="kW"
        )

    def create_components(self):
        """Creates all TESPy components."""
        self.cycle_closer = CycleCloser('cycle closer')
        self.condenser = SimpleHeatExchanger('condenser')
        self.evaporator = SimpleHeatExchanger('evaporator')
        self.expansion_valve = Valve('expansion valve')
        self.compressor = Compressor('compressor')

    def create_connections(self):
        """Creates and adds all connections to the network."""
        c1 = Connection(self.cycle_closer, 'out1', self.evaporator, 'in1', label='1')
        c2 = Connection(self.evaporator, 'out1', self.compressor, 'in1', label='2')
        c3 = Connection(self.compressor, 'out1', self.condenser, 'in1', label='3')
        c4 = Connection(self.condenser, 'out1', self.expansion_valve, 'in1', label='4')
        c0 = Connection(self.expansion_valve, 'out1', self.cycle_closer, 'in1', label='0')
        self.heat_pump.add_conns(c1, c2, c3, c4, c0)

    def parametrize_components(self):
        """Sets fixed component and cycle boundary conditions."""
        
        # Component parameters (fixed)
        self.evaporator.set_attr(pr=1)
        self.compressor.set_attr(eta_s=0.85)

        # Connection parameters (fixed cycle boundary conditions)
        self.heat_pump.get_conn('2').set_attr(T=20, x=1, fluid={self.fluid: 1})
        self.heat_pump.get_conn('4').set_attr(T=80, x=0)

    def run_simulation(self, energy_list, df2):
        """Runs the simulation loop based on the energy list."""
        
        # Use the condenser component defined in the class
        condenser = self.condenser
        compressor = self.compressor
        evaporator = self.evaporator
        
        count = 1
        for energy_val in energy_list:

            print("Loop val is")
            print(count)
            # Set the variable parameter for the loop (Condenser Heat Duty)
            condenser.set_attr(pr=1, Q=float(energy_val))
            
            # Solve the network
            self.heat_pump.solve(mode='design')

            try:
                print(f'COP = {abs(condenser.Q.val) / compressor.P.val}')
                self.cop.append(abs(condenser.Q.val) / compressor.P.val)
                self.compressor_power.append(compressor.P.val)
                
                # Note: Heat rate is Q in kW divided by 3600 (seconds in an hour) 
                # to get kWh/s. This calculation is kept as in original code.
                self.heat_rate_condenser.append(condenser.Q.val / 3600)
                self.heat_rate_evaporator.append(evaporator.Q.val / 3600)
            
            except:
                # Handle cases where P.val or Q.val might be zero or fail
                self.cop.append(0)
                self.compressor_power.append(compressor.P.val)
                self.heat_rate_condenser.append(0)
                self.heat_rate_evaporator.append(0)
            
            count += 1
            
        return df2['start measurement'].tolist() # Return time data for plotting