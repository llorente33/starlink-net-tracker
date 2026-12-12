import httpx, pytest

class TestWeather:
    @pytest.mark.asyncio
    async def test_happy_http_request(self):
        valid_url = "https://api.open-meteo.com/v1/forecast?latitude=40.416782&longitude=-3.703507&current=temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,rain,snowfall&timezone=Europe%2FBerlin"

        async with httpx.AsyncClient() as client:
            response = await client.get(valid_url)
            assert response.status_code == httpx.codes.OK


    @pytest.mark.asyncio
    async def test_failed_http_request(self):
        invalid_url = "https://api.open-meteo.com/v1/forecast?latitude=95.416782&longitude=-3.703507&current=temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,rain,snowfall&timezone=Europe%2FBerlin"
    
        async with httpx.AsyncClient() as client:
            response = await client.get(invalid_url)
            response_json = response.json()
            assert response_json["error"] == True
            assert response_json["reason"] == "Latitude must be in range of -90 to 90°. Given: 95.41678."
