"""
URL Shortener API - Grist Service

Handles all interactions with Grist database.
"""

import httpx
from typing import Optional, Dict, Any
import json
import os
from ..config import settings


class GristService:
    """
    Service class for interacting with Grist API.
    
    Grist API documentation: https://support.getgrist.com/api/
    """
    
    def __init__(self, api_key: str, doc_id: str, table_name: str = "url_shortener"):
        """
        Initialize the Grist service.
        
        Args:
            api_key: Grist API key
            doc_id: Grist document ID
            table_name: Name of the table to use (default: 'url_shortener')
        """
        self.api_key = api_key
        self.doc_id = doc_id
        self.table_name = table_name
        self.base_url = f"https://api.getgrist.com/api/docs/{self.doc_id}"
        
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    async def create_url_record(self, url_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a new URL record in Grist.
        
        Args:
            url_data: Dictionary containing URL data to insert
            
        Returns:
            Dict: The created record data
            
        Raises:
            Exception: If the API call fails
        """
        url = f"{self.base_url}/tables/{self.table_name}/records"
        
        # Prepare the payload
        payload = {
            "records": [url_data]
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    url,
                    headers=self.headers,
                    data=json.dumps(payload)
                )
                
                response.raise_for_status()
                data = response.json()
                
                # Return the first created record
                if data and "records" in data and len(data["records"]) > 0:
                    return data["records"][0]
                
                return url_data
                
        except httpx.HTTPStatusError as e:
            raise Exception(f"Grist API error: {e.response.status_code} - {e.response.text}")
        except Exception as e:
            raise Exception(f"Failed to create URL record: {str(e)}")
    
    async def get_url_by_short_id(self, short_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a URL record by its short ID.
        
        Args:
            short_id: The short ID to search for
            
        Returns:
            Dict or None: The URL record if found, None otherwise
            
        Raises:
            Exception: If the API call fails
        """
        url = f"{self.base_url}/tables/{self.table_name}/records"
        
        # Filter by short_id
        params = {
            "filter": json.dumps({
                "short_id": short_id
            })
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    url,
                    headers=self.headers,
                    params=params
                )
                
                response.raise_for_status()
                data = response.json()
                
                # Return the first matching record
                if data and "records" in data and len(data["records"]) > 0:
                    return data["records"][0]["fields"]
                
                return None
                
        except httpx.HTTPStatusError as e:
            raise Exception(f"Grist API error: {e.response.status_code} - {e.response.text}")
        except Exception as e:
            raise Exception(f"Failed to get URL by short ID: {str(e)}")
    
    async def increment_clicks(self, short_id: str) -> bool:
        """
        Increment the click count for a URL record.
        
        Args:
            short_id: The short ID of the URL to update
            
        Returns:
            bool: True if update was successful
            
        Raises:
            Exception: If the API call fails
        """
        # First, get the current record
        record = await self.get_url_by_short_id(short_id)
        
        if not record:
            raise Exception(f"URL record with short_id {short_id} not found")
        
        # Get the record ID from Grist
        record_id = record.get("id")
        if not record_id:
            raise Exception("Invalid record data - missing ID")
        
        # Increment clicks
        current_clicks = record.get("clicks", 0)
        new_clicks = current_clicks + 1
        
        url = f"{self.base_url}/tables/{self.table_name}/records/{record_id}"
        
        payload = {
            "fields": {
                "clicks": new_clicks
            }
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.patch(
                    url,
                    headers=self.headers,
                    data=json.dumps(payload)
                )
                
                response.raise_for_status()
                return True
                
        except httpx.HTTPStatusError as e:
            raise Exception(f"Grist API error: {e.response.status_code} - {e.response.text}")
        except Exception as e:
            raise Exception(f"Failed to increment clicks: {str(e)}")
    
    async def list_all_urls(self, limit: int = 100) -> list:
        """
        List all URL records.
        
        Args:
            limit: Maximum number of records to return
            
        Returns:
            list: List of URL records
            
        Raises:
            Exception: If the API call fails
        """
        url = f"{self.base_url}/tables/{self.table_name}/records"
        
        params = {
            "limit": limit
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    url,
                    headers=self.headers,
                    params=params
                )
                
                response.raise_for_status()
                data = response.json()
                
                if data and "records" in data:
                    return [record["fields"] for record in data["records"]]
                
                return []
                
        except httpx.HTTPStatusError as e:
            raise Exception(f"Grist API error: {e.response.status_code} - {e.response.text}")
        except Exception as e:
            raise Exception(f"Failed to list URLs: {str(e)}")
    
    async def delete_url_record(self, short_id: str) -> bool:
        """
        Delete a URL record by its short ID.
        
        Args:
            short_id: The short ID of the URL to delete
            
        Returns:
            bool: True if deletion was successful
            
        Raises:
            Exception: If the API call fails
        """
        # First, get the record to find its ID
        record = await self.get_url_by_short_id(short_id)
        
        if not record:
            raise Exception(f"URL record with short_id {short_id} not found")
        
        record_id = record.get("id")
        if not record_id:
            raise Exception("Invalid record data - missing ID")
        
        url = f"{self.base_url}/tables/{self.table_name}/records/{record_id}"
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.delete(
                    url,
                    headers=self.headers
                )
                
                response.raise_for_status()
                return True
                
        except httpx.HTTPStatusError as e:
            raise Exception(f"Grist API error: {e.response.status_code} - {e.response.text}")
        except Exception as e:
            raise Exception(f"Failed to delete URL record: {str(e)}")
