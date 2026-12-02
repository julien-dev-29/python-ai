class Account(object):
    ID_COUNT = 1

    def __init__(self, name, **kwargs):
        self.__dict__.update(kwargs)
        self.id = self.ID_COUNT
        Account.ID_COUNT += 1
        self.name = name

        if not hasattr(self, 'value'):
            self.value = 0

        if self.value < 0:
            raise AttributeError("Attribute value cannot be negative.")
        
        if not isinstance(self.name, str):
            raise AttributeError("Attribute name must be a str object.")
        
    def transfer(self, amount):
        self.value += amount

    def debit(self, amount):
        self.value -= amount

class Bank(object):
    """The bank"""

    def __init__(self):
        self.accounts: list[Account] = []

    def add(self, new_account: Account):
        if not new_account or not isinstance(new_account, Account):
            return False 
        elif new_account in self.accounts:
            return False
        self.accounts.append(new_account)
        return True
    
    def get_account(self, name: str) -> Account: 
        return next((acc for acc in self.accounts if acc.name == name), None)

    def transfert(self, origin: str, dest: str, amount: float):
        accOrigin = self.get_account(name=origin)
        accDest = self.get_account(name=dest)

        if accOrigin is None or accDest is None:
            return False
        
        if self._is_corrupted(accOrigin) or self._is_corrupted(accDest):
            return False

        if origin == dest:
            return True

        if amount < 0:
            return False
        
        if accOrigin.value < amount:
             return False
        
        accOrigin.debit(amount=amount)
        accDest.transfer(amount=amount)

        return True

    def _is_corrupted(self, account: Account):
        attributes = __dict__(account)

        if len(attributes) % 2 == 0:
            return True
        
        if any(attr.startswith('b') for attr in attributes):
            return True
        
        if not any(attr.startswith(("zip", "addr"))  for attr in attributes):
            return True

        if not all(attr in attributes for attr in ("name", "id", "value")):
            return True

        if not isinstance(account.name, str):
            return True

        if not isinstance(account.id, int):
            return True

        if not isinstance(account.value, (int, float)):
            return True

        return False

    def fix_account(self, name):
        if not name or not isinstance(name, str):
            return False

        account = self.get_account(name)

        if account is None:
            return False
        
        for attr in list(account.__dict__.keys()):
            if attr.startswith("b"):
                delattr(account, attr)

        if not hasattr(account, "id") or not isinstance(account.id, int):
            account.id = Account.ID_COUNT
            Account.ID_COUNT += 1

        if not hasattr(account, "name") or not isinstance(account.name, str):
            account.name = name

        if not hasattr(account, "value") or not isinstance(account.value, (float, int)):
            account.value = 0

        if not any(attr.startswith(("zip", "addr")) for attr in dir(account)):
            account.zip_code = None
        
        if len(dir(account)) % 2 == 0:
            if not hasattr(account, "repair_marker"):
                account.repair_marker = True
        else:
            if hasattr(account, "repair_marker"):
                del account.repair_marker

        return not self._is_corrupted(account)

account1= Account("1", value = 200)
account2 = Account("2", value = 200)

bank = Bank()

bank.add(account1)
bank.add(account2)

bank.transfert(origin="1", dest="2", amount=100)