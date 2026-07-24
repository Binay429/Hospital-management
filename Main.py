from Admin import Admin
from Doctor import Doctor
from Patient import Patient

def main():
    admin = Admin('admin', '123', 'B1 1AB')  # username is 'admin', password is '123'
    doctors = [
        Doctor('John', 'Smith', 'Internal Med.'), 
        Doctor('Jone', 'Smith', 'Pediatrics'), 
        Doctor('Jone', 'Carlos', 'Cardiology')
    ]
    patients = [
        Patient('Sara', 'Smith', 20, '07012345678', 'B1 234'), 
        Patient('Mike', 'Jones', 37, '07555551234', 'L2 2AB'), 
        Patient('David', 'Smith', 15, '07123456789', 'C1 ABC')
    ]
    discharged_patients = []

    while True:
        try:
            if admin.login():
                break
            else:
                print('Incorrect username or password. Please try again.')
        except Exception as e:
            print(f"An error occurred during login: {e}")
    
    while True:
        print('\nChoose an operation:')
        print(' 1- Register/view/update/delete doctor')
        print(' 2- Discharge patients')
        print(' 3- View discharged patients')
        print(' 4- Assign doctor to a patient')
        print(' 5- Update admin details')
        print(' 6- View patient list')
        print(' 7- Register a new patient')
        print(' 8- Quit')

        op = input('Option: ').strip()

        if op == '1':
            admin.doctor_management(doctors)
        
        elif op == '2':
            admin.view_patient(patients)
            while True:
                op = input('Do you want to discharge a patient (Y/N): ').strip().lower()
                if op in ['yes', 'y']:
                    admin.discharge(patients, discharged_patients)
                elif op in ['no', 'n']:
                    break
                else:
                    print('Invalid input. Please enter Y or N.')
        
        elif op == '3':
            admin.view(discharged_patients)
        
        elif op == '4':
            admin.assign_doctor_to_patient(patients, doctors)
        
        elif op == '5':
            admin.update_details()
        
        elif op == '6':
            print("\nList of Patients:")
            for patient in patients:
                print(patient)
        
        elif op == '7':
            print("\nRegister a new patient:")
            first_name = input("Enter first name: ").strip()
            last_name = input("Enter last name: ").strip()
            age = input("Enter age: ").strip()
            phone = input("Enter phone number: ").strip()
            address = input("Enter address: ").strip()
            
            try:
                age = int(age)
                new_patient = Patient(first_name, last_name, age, phone, address)
                patients.append(new_patient)
                print("New patient registered successfully!")
            except ValueError:
                print("Invalid age. Please enter a valid number.")
        
        elif op == '8':
            print("Exiting program...")
            break
        
        else:
            print('Invalid option. Please try again.')

if __name__ == '__main__':
    main()
