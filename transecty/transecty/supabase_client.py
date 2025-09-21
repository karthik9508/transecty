from supabase import create_client, Client
from django.conf import settings


def get_supabase_client() -> Client:
    """
    Create and return a Supabase client instance.
    """
    if not settings.SUPABASE_URL or not settings.SUPABASE_ANON_KEY:
        raise ValueError("Supabase URL and ANON KEY must be set in environment variables")

    supabase: Client = create_client(settings.SUPABASE_URL, settings.SUPABASE_ANON_KEY)
    return supabase


def get_supabase_admin_client() -> Client:
    """
    Create and return a Supabase admin client instance with service role key.
    Use this for server-side operations that bypass RLS.
    """
    if not settings.SUPABASE_URL or not settings.SUPABASE_SERVICE_ROLE_KEY:
        raise ValueError("Supabase URL and SERVICE ROLE KEY must be set in environment variables")

    supabase: Client = create_client(settings.SUPABASE_URL, settings.SUPABASE_SERVICE_ROLE_KEY)
    return supabase


class SupabaseService:
    """
    Service class for Supabase operations
    """

    def __init__(self, use_admin=False):
        self.client = get_supabase_admin_client() if use_admin else get_supabase_client()

    def create_record(self, table: str, data: dict):
        """Create a new record in the specified table"""
        return self.client.table(table).insert(data).execute()

    def get_records(self, table: str, filters: dict = None, limit: int = None):
        """Get records from the specified table"""
        query = self.client.table(table).select("*")

        if filters:
            for key, value in filters.items():
                query = query.eq(key, value)

        if limit:
            query = query.limit(limit)

        return query.execute()

    def update_record(self, table: str, record_id: str, data: dict):
        """Update a record in the specified table"""
        return self.client.table(table).update(data).eq("id", record_id).execute()

    def delete_record(self, table: str, record_id: str):
        """Delete a record from the specified table"""
        return self.client.table(table).delete().eq("id", record_id).execute()

    def get_record_by_id(self, table: str, record_id: str):
        """Get a single record by ID"""
        return self.client.table(table).select("*").eq("id", record_id).single().execute()