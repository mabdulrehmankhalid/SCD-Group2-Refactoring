
# Trip Service - UML Class Diagram

```mermaid
classDiagram
    class User {
        +list trips
        +list friends
        +addFriend(user)
        +addTrip(trip)
        +getFriends()
    }

    class Trip {
    }

    class TripService {
        +getTripsByUser(user, logged_user_provider, trips_provider)
    }

    User "1" --> "*" Trip : has trips
    User "1" --> "*" User : friends
    TripService ..> User : uses
    TripService ..> Trip : retrieves
```
