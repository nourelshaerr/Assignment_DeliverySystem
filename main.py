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
        self._description = desc

    def getWeight(self):
        return self._weight
    def setWeight(self,weight):
        self._weight = weight

    def getDeliveryFee(self):
        return self._deliveryFee
    def __setDeliveryFee(self, fee):
        self._deliveryFee = fee

    def getDestination(self):
        return self._destination
    def setDestination(self,dest):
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
        print("Weight: ",self._weight)
        print("Delivery fees: ",self._deliveryFee)
        print("Destination: ",self._destination.getFullAddress())
        print("Estimated cost: ", self.getEstimatedCost())

class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    def indexer(self, index: int, shipment = None):
        if shipment is None:
            if 0 <= index and index < len(self.__shipments):
                return self.__shipments[index]
            else:
                return None
        else:
            if 0 <= index and index < len(self.__shipments):
                self.__shipments[index] = shipment

    def addShipment(self, shipment: Shipment):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        else:
            return False

def main():
    center = DeliveryCenter()

    for i in range(1):
        print("Shipment", i + 1)
        trackingCode = input("Tracking code: ")
        description = input("Description: ")
        weight = float(input("Weight: "))
        deliveryFee = float(input("Delivery fee: "))
        city = input("City: ")
        street = input("Street: ")
        buildingNumber = input("Building number: ")

        destination = DeliveryAddress(city, street, buildingNumber)
        shipment = Shipment(trackingCode, description, weight, deliveryFee, destination)
        center.addShipment(shipment)

    print("--- Shipments ---")
    for i in range(1):
        item = center.indexer(i)
        if item is not None:
            item.printShipment()

main()