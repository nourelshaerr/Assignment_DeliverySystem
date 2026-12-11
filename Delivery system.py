class DeliveryAddress:
    def __init__(self, city: str, street: str, buildingNumber: int):
        self.city = city
        self.street = street
        self.buildingNumber = buildingNumber
    def getFullAddress(self):
        return str(self.buildingNumber) + " " + self.city + " " + self.street

class Shipment:
    def __init__(self, trackingCode: str, description: str, weight: float
                 ,deliveryFee: float, destination: DeliveryAddress):
        self._trackingCode = trackingCode
        self._description = description
        self._weight = weight
        self._deliveryFee = deliveryFee
        self._destination = destination

    def getTrackingCode(self):
        return self._trackingCode

    def getDescription(self):
        return self._description

    def setDescription(self,desc):
        if desc == None or desc == " ":
            print("Error in description")
            return
        self._description = desc

    def getWeight(self):
        return self._weight

    def setWeight(self,weight):
        if weight <= 0:
            print("Error in weight")
            return
        self._weight = weight

    def getDeliveryFee(self):
        return self._deliveryFee

    def __setDeliveryFee(self, fee):
        if fee <= 0:
            print("Error in delivery fee")
            return
        self._deliveryFee = fee

    def getDestination(self):
        return self._destination

    def setDestination(self,dest):
        if dest == None or dest == " ":
            print("Error in destination")
            return
        self._destination = dest

    def getEstimatedCost(self):
        cost = self.getDeliveryFee() + self.getWeight() * 5
        return cost

    def updateDeliveryFee(self,newFee : float):
        if newFee > 0:
            getDeliveryFee = newFee

    def printShipment(self):
        print("Tracking code: ",self._trackingCode)
        print("Description: ",self._description)
        print("Weight: ",self.getWeight())
        print("Delivery fees: ",self._deliveryFee)
        print("Destination: ",self._destination.getFullAddress())
        print("Estimated cost: ", self.getEstimatedCost())

class DeliveryCenter:
    def __init__(self,centerName: str):
        self.centerName = centerName
        self.__shipments = [None] * 20

    def getCenterName(self):
        return self.centerName

    def setCenterName(self,name):
        self.centerName = name

    def indexer(self, index: int, shipment = None):
        if shipment == None:
            if 0 <= index and index < len(self.__shipments):
                return self.__shipments[index]
            else:
                return None
        else:
            if 0 <= index and index < len(self.__shipments):
                self.__shipments[index] = shipment

    def addShipment(self, shipment: Shipment):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] == None:
                self.__shipments[i] = shipment
                return True
        else:
            return False

    def removeShipment(self, trackingCode: str):
        for i in range(len(self.__shipments)):
            x = self.__shipments[i]
            if x.getTrackingCode() == trackingCode:
                self.__shipments[i]= None
                return
        print("NOT FOUND")
        return

    def printAllShipments(self):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] == None:
                break
            print(f"Shipment {i + 1}:", self.__shipments[i])
        return

    def searchShipment(self, trackingCode: str):
        for i in range(len(self.__shipments)):
            x = self.__shipments[i]
            if x.getTrackingCode() == trackingCode:
                return x
        print("NOT FOUND")
        return

class StandardShipment(Shipment):
    def __init__(self, trackingCode: str, description: str, weight: float
        ,deliveryFee: float, destination: DeliveryAddress):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)

    def printShipment(self):
        print("==== STANDARD SHIPMENT ====")
        Shipment.printShipment(self)

class ExpressShipment(Shipment):
    def __init__(self, trackingCode: str, description: str, weight: float
        ,deliveryFee: float, destination: DeliveryAddress, extraFee: float):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)
        self._extraFee = extraFee

    def getExtraFee(self):
        return self._extraFee

    def setExtraFee(self, fee):
        if fee < 0:
            print("Error in extra fee")
            return
        self._extraFee = fee

    def getEstimatedCost(self):
        return self.getDeliveryFee() + self.getWeight() * 5 + self.getExtraFee()

    def printShipment(self):
        print("==== EXPRESS SHIPMENT ====")
        Shipment.printShipment(self)
        print("Extra Fee: ", self._extraFee())

class InternationalShipment(Shipment):
    def __init__(self, trackingCode: str, description: str, weight: float
        ,deliveryFee: float, destination: DeliveryAddress, destinationCountry: str
        ,customsFee: float):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)
        self._destinationCountry = destinationCountry
        self._customsFee = customsFee

    def getDestinationCountry(self):
        return self._destinationCountry

    def setDestinationCountry(self, des):
        if des == None or des == " ":
            print("Error in destination country")
            return
        self._destinationCountry = des

    def getCustomsFee(self):
        return self._customsFee

    def setCustomsFee(self, fee):
        if fee < 0:
            print("Error in customs fee")
            return
        self._customsFee = fee

    def getEstimatedCost(self):
        return self.getDeliveryFee() + self.getWeight() * 5 + self.getCustomsFee()

    def printShipment(self):
        print("==== INTERNATIONAL SHIPMENT ====")
        Shipment.printShipment(self)
        print("Destination Country: ", self._destinationCountry)
        print("CustomsFee: ", self._customsFee())


def main():
    centerName = input("Enter the name of the center: ")
    center = DeliveryCenter(centerName)

    for i in range(3):
        print("For standard shipment click 1")
        print("For express shipment click 2")
        print("For international shipment click 3")
        num = int(input("Choose a number: "))
        if num == 1:
            trackingCode = input("Enter the tracking code: ")
            description = input("Enter the description: ")
            weight = float(input("Enter the weight: "))
            deliveryFee = float(input("Enter the delivery fee: "))
            destination = input("Enter the destination address: ")
            stsh = StandardShipment(trackingCode, description, weight, deliveryFee, destination)
            center.addShipment(stsh)
            print("==== SHIPMENT ADDED ====")
        elif num == 2:
            trackingCode = input("Enter the tracking code: ")
            description = input("Enter the description: ")
            weight = float(input("Enter the weight: "))
            deliveryFee = float(input("Enter the delivery fee: "))
            destination = input("Enter the destination address: ")
            extraFee = float(input("Enter the extra fee: "))
            exsh = ExpressShipment(trackingCode, description, weight, deliveryFee, destination,extraFee)
            center.addShipment(exsh)
            print("==== SHIPMENT ADDED ====")
        elif num == 3:
            trackingCode = input("Enter the tracking code: ")
            description = input("Enter the description: ")
            weight = float(input("Enter the weight: "))
            deliveryFee = float(input("Enter the delivery fee: "))
            destination = input("Enter the destination address: ")
            destinationCountry = input("Enter the destination country: ")
            customsFee = float(input("Enter the custom fee: "))
            insh = InternationalShipment(trackingCode, description, weight, deliveryFee, destination
                                         , destinationCountry, customsFee)
            center.addShipment(insh)
            print("==== SHIPMENT ADDED ====")

    while True:
        print("To remove a shipment click 1")
        print("To search for a shipment click 2")
        print("To print the center's shipment click 3")
        print("To end the code click 4")
        num = int(input("Choose a number: "))
        if num == 1:
            trackingCode = input("Enter the tracking code of the shipment: ")
            center.removeShipment(trackingCode)
            print("==== SHIPMENT REMOVED ====")
        elif num == 2:
            trackingCode = input("Enter the tracking code of the shipment: ")
            print(center.searchShipment(trackingCode))
        elif num == 3:
            center.printAllShipments()
        elif num == 4:
            break


main()