from src.models import Apartment, Bill, Parameters, Tenant, Transfer
from src.models import ApartmentSettlement

class Manager:
    def __init__(self, parameters: Parameters):
        self.parameters = parameters 

        self.apartments = {}
        self.tenants = {}
        self.transfers = []
        self.bills = []
       
        self.load_data()

    def load_data(self):
        self.apartments = Apartment.from_json_file(self.parameters.apartments_json_path)
        self.tenants = Tenant.from_json_file(self.parameters.tenants_json_path)
        self.transfers = Transfer.from_json_file(self.parameters.transfers_json_path)
        self.bills = Bill.from_json_file(self.parameters.bills_json_path)

    def check_tenants_apartment_keys(self) -> bool:
        for tenant in self.tenants.values():
            if tenant.apartment not in self.apartments:
                return False
        return True
    
    def get_apartment_costs(self,apartment_key, year=None, month=None):
            if apartment_key not in self.apartments:
                return None
            if month is not None and not (1 <= month <=12):
                raise ValueError(f"Nieprawdiłowy miesiąc: {month} Miesiąc musi być z przedziału 1-12")
            total_costs=0.0
            
            for bill in self.bills:
                if bill.apartment==apartment_key and (bill.settlement_year==year or year is None) and (bill.settlement_month==month or month is None):
                    total_costs+=bill.amount_pln
            return total_costs
        


    def create_apartment_settlement(self, apartment_key: str, year: int, month: int):
        if apartment_key not in self.apartments:
            return None
            
   
        costs = self.get_apartment_costs(apartment_key, year, month)
        
      
        if costs is None:
            return None
            
       
        transfers_sum = 0.0
        calculated_balance = transfers_sum - costs
        
        return ApartmentSettlement(
            apartment=apartment_key,        
            year=year,
            month=month,
            total_rent_pln=0.0,              
            total_bills_pln=costs,           
            total_due_pln=calculated_balance 
        )