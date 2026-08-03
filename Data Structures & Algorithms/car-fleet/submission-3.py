
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if not position:
            return 0

        cMap = dict()
        for i, p in enumerate(position):
            cMap[p] = speed[i]
        
        orderedCars = position.copy()
        orderedCars.sort()
        print('order cars: {}'.format(orderedCars))

        orderedCars.reverse()
        print('reversed order cars: {}'.format(orderedCars))

        time = (target - orderedCars[0]) / cMap[orderedCars[0]]
        print('time: {}'.format(time))
        fleetLength = 1
        fleetCount = 1
        for c in orderedCars[1:]:
            if c + time * cMap[c] >= target:
                fleetLength += 1
            else:
                time = (target - c) / cMap[c]
                fleetTarget = c + time * cMap[c]
                fleetLength = 1
                fleetCount += 1
                
        
        return fleetCount