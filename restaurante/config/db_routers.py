class SupabaseRouter:
    """
    A router to control all database operations on models in the
    menu application.
    """
    def db_for_read(self, model, **hints):
        """
        Attempts to read menu models go to supabase_ro.
        """
        if model._meta.app_label == 'menu':
            return 'supabase_ro'
        return None

    def db_for_write(self, model, **hints):
        """
        Attempts to write menu models go to supabase_ro (though it's read-only).
        """
        if model._meta.app_label == 'menu':
            return 'supabase_ro'
        return None

    def allow_relation(self, obj1, obj2, **hints):
        """
        Allow relations if a model in the menu app is involved.
        """
        if (
            obj1._meta.app_label == 'menu' or
            obj2._meta.app_label == 'menu'
        ):
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Make sure the menu app only appears in the 'supabase_ro'
        database.
        """
        if app_label == 'menu':
            return db == 'supabase_ro'
        return None
