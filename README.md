# Veckouppgift 2 - Testautomatisering och testverktyg | TAPHT25D


### Uppgift 0: Projektstruktur
Skapade ett projekt enligt projektstrukturens regler inclusive ett enkelt testfall (tests/unit/test_simple_case_subtract.py) för att kontrollera att projektet kan köras med pytest.

**Kör test case i terminalen:**
```bash
pytest tests/unit/test_simple_case_substract.py -v
```

----
### Uppgift 1: Diskussion - egen övning
Egen uppgift i foldern src/uppgift_1_invitation testas med integrationstester, där markers och spy används.

**Kör test case i terminalen:**
```bash
pytest tests/integration/test_invitation.py -v
```

---

### Uppgift 2: Anmälningar
Enhetstest och integrationstest för Event och MemberService klasserna finns i foldern src/uppgift_2_anmalningar.

**Kör test case i terminalen:**
```bash
pytest tests/integration/test_event.py -v
pytest tests/unit/test_event.py -v
pytest tests/unit/test_member_service.py -v
```

### Uppgift 3: Kundvagn
Integrationstest mellan ShoppingCart och Inventory klasser.

**Kör test case i terminalen:**
```bash
pytest tests/integration/test_shopping_cart.py -v 

```

### Uppgift 4: Spårbara transaktioner
Integrationstest mellan BankAccount, Transaction och Logger klasser.


**Kör test case i terminalen:**
```bash
pytest tests/integration/test_bank_transactions.py -v 

```
### Uppgift 5: Betalningar
> **TODO:** 