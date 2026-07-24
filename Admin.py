from Doctor import Doctor

class Admin:
    def __init__(self, username, password, address=''):
        self.__username = username
        self.__password = password
        self.__address = address

    def view(self, a_list): 
        for index, item in enumerate(a_list):
            print(f'{index+1:3}|{item}')

    def login(self):
        
        print("-----Login-----")
        username = input('Enter the username: ')
        password = input('Enter the password: ')
        if username == self.__username and password == self.__password:
            print("Login successful!")
            return username
        else:
            raise Exception("Incorrect username or password.")

    def find_index(self, index, doctors):
        return 0 <= index < len(doctors)

    def get_doctor_details(self):
        first_name = input("Enter doctor's first name: ")
        surname = input("Enter doctor's surname: ")
        speciality = input("Enter doctor's speciality: ")
        return first_name, surname, speciality

    def doctor_management(self, doctors):
        print("-----Doctor Management-----")
        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete')

        op = input('Input: ')

        if op == '1': 
            print("-----Register-----")
            first_name, surname, speciality = self.get_doctor_details()

            for doctor in doctors:
                if first_name == doctor.get_first_name() and surname == doctor.get_surname():
                    print('Name already exists.')
                    return  

            new_doctor = Doctor(first_name, surname, speciality)
            doctors.append(new_doctor)
            print('Doctor registered.')

        elif op == '2':  
            print("-----List of Doctors-----")
            self.view(doctors)

        elif op == '3':  
            while True:
                print("-----Update Doctor's Details-----")
                print('ID | Full Name | Speciality')
                self.view(doctors)
                
                try:
                    index = int(input('Enter the ID of the doctor: ')) - 1
                    if self.find_index(index, doctors):
                        break
                    else:
                        print("Doctor not found.")
                except ValueError:
                    print('Invalid ID. Please enter a number.')

            print('Choose the field to be updated:')
            print(' 1 - First name')
            print(' 2 - Surname')
            print(' 3 - Speciality')

            op = input('Input: ')
            if op == '1':
                doctors[index].set_first_name(input("Enter new first name: "))
            elif op == '2':
                doctors[index].set_surname(input("Enter new surname: "))
            elif op == '3':
                doctors[index].set_speciality(input("Enter new speciality: "))
            else:
                print("Invalid option.")

        elif op == '4':  
            print("-----Delete Doctor-----")
            self.view(doctors)
            try:
                doctor_index = int(input('Enter the ID of the doctor to be deleted: ')) - 1
                if self.find_index(doctor_index, doctors):
                    del doctors[doctor_index]
                    print('Doctor deleted successfully.')
                else:
                    print('Invalid doctor ID.')
            except ValueError:
                print("Invalid input. Please enter a number.")

        else:
            print('Invalid operation chosen. Check your input!')

    def view_patient(self, patients):
        print("-----View Patients-----")
        print('ID | Full Name | Doctor | Age | Mobile | Postcode ')
        self.view(patients)

    def assign_doctor_to_patient(self, patients, doctors):
        print("-----Assign Doctor to Patient-----")
        self.view(patients)
        
        try:
            patient_index = int(input('Enter the patient ID: ')) - 1
            if self.find_index(patient_index, patients):
                print("-----Doctors Select-----")
                self.view(doctors)
                
                doctor_index = int(input('Enter the doctor ID: ')) - 1
                if self.find_index(doctor_index, doctors):
                    patients[patient_index].link(doctors[doctor_index])
                    doctors[doctor_index].add_patient(patients[patient_index])
                    print('Doctor assigned successfully.')
                else:
                    print('Invalid doctor ID.')
            else:
                print('Invalid patient ID.')
        except ValueError:
            print('Invalid input. Please enter a number.')

    def discharge(self, patients, discharged_patients):
        print("-----Discharge Patient-----")
        try:
            patient_index = int(input('Enter the patient ID: ')) - 1
            if self.find_index(patient_index, patients):
                discharged_patients.append(patients.pop(patient_index))
                print('Patient discharged successfully.')
            else:
                print('Invalid patient ID.')
        except ValueError:
            print('Invalid input. Please enter a number.')

    def view_discharge(self, discharged_patients):
        print("-----Discharged Patients-----")
        self.view(discharged_patients)

    def update_details(self):
        print('Choose the field to be updated:')
        print(' 1 - Username')
        print(' 2 - Password')
        print(' 3 - Address')

        op = input('Input: ')

        if op == '1':
            self.__username = input("Enter new username: ")
            print("Username updated successfully.")
        elif op == '2':
            new_password = input('Enter the new password: ')
            confirm_password = input('Confirm new password: ')
            if new_password == confirm_password:
                self.__password = new_password
                print("Password updated successfully.")
            else:
                print("Passwords do not match.")
        elif op == '3':
            self.__address = input("Enter new address: ")
            print("Address updated successfully.")
        else:
            print('Invalid option.')
