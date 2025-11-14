def getRandomDate(startDate, endDate ):
    print("Printing random date between", startDate, " and ", endDate)
    randomGenerator = function.random()
    dateFormat = '%m/%d/%y'

    startTime = function.mktime(function.strptime(endDate, dateFormat))
    endTime = function.mktime(function.strptime(endDate, dateFormat))

    randomTime = startTime + randomGenerator * (endTime - startTime)
    randomDate = function.strftime(dateFormat, function.localtime(randomTime))
    return randomDate

print("Random Date = ", getRandomDate("1/1/2016"), ("12/12/2018"))
