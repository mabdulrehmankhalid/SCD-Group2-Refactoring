
import unittest
from unittest.mock import patch
import tripservice


class TestTripService(unittest.TestCase):

    def test_user_initializes_empty_trips(self):
        user = tripservice.User()
        self.assertEqual([], user.trips)

    def test_user_initializes_empty_friends(self):
        user = tripservice.User()
        self.assertEqual([], user.friend)

    def test_get_trips_raises_when_no_user_logged_in(self):
        user = tripservice.User()

        with patch.object(
            tripservice, "_getLoggedUser", return_value=None
        ):
            with self.assertRaises(
                tripservice.UserNotLoggedInException
            ):
                tripservice.getTripsByUser(user)


if __name__ == "__main__":
    unittest.main()
