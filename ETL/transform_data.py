from datetime import datetime
import logging

class WeatherDataValidator:
    @staticmethod
    def validate_city(city: str) -> str:
        if not isinstance(city, str) or len(city.strip()) == 0:
            raise ValueError("Invalid city name")
        return city.strip()

    @staticmethod
    def validate_temperature(temp: any) -> float:
        try:
            return float(temp)
        except (ValueError, TypeError):
            raise ValueError("Temperature must be a number")

    @staticmethod
    def validate_wind_speed(speed: any) -> float:
        try:
            speed = float(speed)
            if speed < 0:
                raise ValueError("Wind speed cannot be negative")
            return speed
        except (ValueError, TypeError):
            raise ValueError("Wind speed must be a number")

    @staticmethod
    def validate_datetime(dt_str: str) -> datetime:
        try:
            dt = datetime.strptime(dt_str, '%Y-%m-%d %H:%M')
            return dt
        except (ValueError, TypeError):
            raise ValueError("Invalid datetime format")
        
    @staticmethod
    def validate_utc_offset(offset: str) -> float:
        try:
            offset_hours = float(offset)
            return offset_hours
        except (ValueError, TypeError):
            raise ValueError("Invalid UTC offset format")
        
def transform_and_validate(ti):
    logging.info('Validating and transforming data...')
    try:
        raw_data = ti.xcom_pull(task_ids = 'extract_weather_data')
        validator = WeatherDataValidator()
        
        return {
            'city': validator.validate_city(raw_data['location']['name']),
            'temperature': validator.validate_temperature(raw_data['current']['temperature']),
            'weather_description': ', '.join(raw_data['current']['weather_descriptions']),
            'wind_speed': validator.validate_wind_speed(raw_data['current']['wind_speed']),
            'localtime': validator.validate_datetime(raw_data['location']['localtime']),
            'utc_offset': validator.validate_utc_offset(raw_data['location']['utc_offset'])
        }
    except (KeyError, ValueError) as e:
        logging.info(f"Data validation error: {e}")
        raise
