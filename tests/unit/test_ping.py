from starlink_net_tracker.ping import ping

def test_happy_ping():
    GOOGLE_DNS_SERVER = "8.8.8.8"
    
    rtt_ms = ping(GOOGLE_DNS_SERVER)
    assert isinstance(rtt_ms, float) == True

def test_failed_ping():
    MOCK_DNS_SERVER = "1.9.8.4"

    assert ping(MOCK_DNS_SERVER) == None

