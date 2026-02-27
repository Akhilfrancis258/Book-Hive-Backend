from rest_framework import serializers

from .models import Book,BookType,Author

# book type name serializers
class BookTypeNameReadSerializer(serializers.ModelSerializer):

    class Meta:

        model = BookType

        fields = '__all__'

class BookTypeNameWriteSerializer(serializers.ModelSerializer):

    class Meta:

        model = BookType

        fields = '__all__'

# book type serializers
class BookTypeReadSerializer(serializers.ModelSerializer):

    name = BookTypeNameReadSerializer

    class Meta:

        model = BookType

        fields = '__all__'

class BookTypeWriteSerializer(serializers.ModelSerializer):

    class Meta:

        model = BookType

        fields = '__all__'
       
# author serializers
class AuthorReadSerializer(serializers.ModelSerializer):

    class Meta:

        model = Author

        fields = '__all__'

class AuthorWriteSerializer(serializers.ModelSerializer):

    class Meta:

        model = Author

        exclude = ['uuid','acive_status']       

# bookserializers
class BookReadSerializer(serializers.ModelSerializer):

    type = BookTypeReadSerializer()

    author = AuthorReadSerializer()

    category = serializers.SerializerMethodField()

    def get_category(self,obj):

        if obj.published_year > 2000:

            return 'new'
        
        else:

            return 'old'

    class Meta:

        model = Book

        fields = '__all__'

class BookWriteSerializer(serializers.ModelSerializer):

    class Meta:

        model = Book

        exclude = ['uuid','active_status']