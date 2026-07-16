# 🔌 Documentación de APIs
## House of Dreams Dashboard

Esta documentación detalla todas las APIs utilizadas en el proyecto.

## 📋 Índice

- [Configuración General](#-configuración-general)
- [API de Propiedades](#-api-de-propiedades)
- [API de Leads](#-api-de-leads)
- [API de Brokers/Agentes](#-api-de-brokersagentes)
- [API de IA](#-api-de-ia)
- [API de Usuarios](#-api-de-usuarios)
- [Autenticación](#-autenticación)
- [Manejo de Errores](#-manejo-de-errores)

## 🔧 Configuración General

### Base URLs
```typescript
const APIs = {
  propertyApi: 'https://a9jxvx1to6.execute-api.us-east-1.amazonaws.com/dev',
  leadsApi: 'https://8yinggkqqe.execute-api.us-east-1.amazonaws.com/dev',
  brokerApi: 'https://enxcud6wm4.execute-api.us-east-1.amazonaws.com/dev',
  aiApi: 'https://dcoo8dxgq6.execute-api.us-east-1.amazonaws.com/dev',
  listUsers: 'https://3lic0yw6vh.execute-api.us-east-1.amazonaws.com/dev'
};
```

### Headers Comunes
```typescript
const defaultHeaders = {
  'Content-Type': 'application/json',
  'Authorization': `Bearer ${jwt_token}`,
  'Access-Control-Allow-Origin': '*'
};
```

### Región AWS
- **Región**: `us-east-1`
- **Cognito Pool**: `us-east-1:c1d62e22-796c-4849-adef-be2843ce1148`

## 🏠 API de Propiedades

### Base URL
`https://a9jxvx1to6.execute-api.us-east-1.amazonaws.com/dev`

### Endpoints

#### 1. Listar Propiedades
```http
GET /properties
```

**Parámetros de Query:**
- `status` (opcional): available, reserved, rented, sold
- `propertyType` (opcional): casa, apartamento, local, etc.
- `city` (opcional): filtro por ciudad
- `minPrice` (opcional): precio mínimo
- `maxPrice` (opcional): precio máximo

**Respuesta:**
```typescript
interface PropertyResponse {
  properties: Property[];
  total: number;
  page: number;
  limit: number;
}

interface Property {
  id: string;
  title: string;
  description?: string;
  status?: PropertyStatus;
  propertyType?: string;
  address?: string;
  city?: string;
  department?: string;
  location?: { lat: number; lng: number };
  salePrice?: number;
  rentPrice?: number;
  adminPrice?: number;
  previousSalePrice?: number;
  previousRentPrice?: number;
  priceReduced?: boolean;
  priceReducedAt?: string;
  builtArea?: number;
  privateArea?: number;
  rooms?: number;
  bathrooms?: number;
  parkingSpots?: number;
  stratum?: number | string;
  builtYear?: number;
  publishedAt?: string;
  availability?: string;
  createdAt?: string;
  updatedAt?: string;
  images?: string[];
  features?: string[];
  nearbyPlaces?: string[];
  videos?: string[];
  virtualTour?: string;
  floorPlan?: string;
  contactInfo?: ContactInfo;
  broker?: BrokerInfo;
}
```

#### 2. Obtener Propiedad por ID
```http
GET /properties/{id}
```

**Parámetros:**
- `id`: ID de la propiedad

**Respuesta:**
```typescript
Property | { error: string }
```

#### 3. Crear Propiedad
```http
POST /properties
Authorization: Bearer {jwt_token}
```

**Body:**
```typescript
{
  title: string;
  description?: string;
  status?: PropertyStatus;
  propertyType?: string;
  address?: string;
  city?: string;
  department?: string;
  salePrice?: number;
  rentPrice?: number;
  // ... otros campos
}
```

**Respuesta:**
```typescript
{
  id: string;
  message: "Property created successfully";
  property: Property;
}
```

#### 4. Actualizar Propiedad
```http
PUT /properties/{id}
Authorization: Bearer {jwt_token}
```

**Body:** Mismo formato que crear propiedad

**Respuesta:**
```typescript
{
  message: "Property updated successfully";
  property: Property;
}
```

#### 5. Eliminar Propiedad
```http
DELETE /properties/{id}
Authorization: Bearer {jwt_token}
```

**Respuesta:**
```typescript
{
  message: "Property deleted successfully";
}
```

## 📧 API de Leads

### Base URL
`https://8yinggkqqe.execute-api.us-east-1.amazonaws.com/dev`

### Endpoints

#### 1. Crear Lead
```http
POST /leads
```

**Body:**
```typescript
{
  name: string;
  email: string;
  phone?: string;
  message?: string;
  propertyId?: string;
  leadType: 'contact' | 'property-inquiry' | 'callback-request';
  source?: string; // 'website', 'whatsapp', 'email', etc.
}
```

**Respuesta:**
```typescript
{
  id: string;
  message: "Lead created successfully";
  lead: {
    id: string;
    name: string;
    email: string;
    phone?: string;
    message?: string;
    propertyId?: string;
    leadType: string;
    source?: string;
    status: 'new' | 'contacted' | 'qualified' | 'closed';
    createdAt: string;
    updatedAt: string;
  }
}
```

#### 2. Listar Leads
```http
GET /leads
Authorization: Bearer {jwt_token}
```

**Parámetros de Query:**
- `status` (opcional): new, contacted, qualified, closed
- `leadType` (opcional): contact, property-inquiry, callback-request
- `startDate` (opcional): fecha inicio (ISO string)
- `endDate` (opcional): fecha fin (ISO string)

#### 3. Actualizar Estado de Lead
```http
PUT /leads/{id}
Authorization: Bearer {jwt_token}
```

**Body:**
```typescript
{
  status: 'new' | 'contacted' | 'qualified' | 'closed';
  notes?: string;
}
```

## 👥 API de Brokers/Agentes

### Base URL
`https://enxcud6wm4.execute-api.us-east-1.amazonaws.com/dev`

### Endpoints

#### 1. Crear Broker
```http
POST /brokers
Authorization: Bearer {jwt_token}
```

**Body:**
```typescript
{
  name: string;
  email: string;
  phone?: string;
  specialties?: string[];
  bio?: string;
  profileImage?: string;
  socialMedia?: {
    linkedin?: string;
    instagram?: string;
    facebook?: string;
  }
}
```

#### 2. Listar Brokers
```http
GET /brokers
```

#### 3. Actualizar Broker
```http
PUT /brokers/{id}
Authorization: Bearer {jwt_token}
```

## 🤖 API de IA

### Base URL
`https://dcoo8dxgq6.execute-api.us-east-1.amazonaws.com/dev`

### Endpoints

#### 1. Generar Descripción
```http
POST /ai/generate-description
Authorization: Bearer {jwt_token}
```

**Body:**
```typescript
{
  propertyType: string;
  rooms: number;
  bathrooms: number;
  area: number;
  location: string;
  features: string[];
  price: number;
  additionalInfo?: string;
}
```

**Respuesta:**
```typescript
{
  description: string;
  tokens_used: number;
  generation_time: number;
}
```

#### 2. Mejorar Descripción Existente
```http
POST /ai/enhance-description
Authorization: Bearer {jwt_token}
```

**Body:**
```typescript
{
  currentDescription: string;
  propertyData: Partial<Property>;
  style?: 'professional' | 'casual' | 'luxury';
}
```

## 👤 API de Usuarios

### Base URL
`https://3lic0yw6vh.execute-api.us-east-1.amazonaws.com/dev`

### Endpoints

#### 1. Listar Usuarios
```http
GET /users
Authorization: Bearer {jwt_token}
```

**Respuesta:**
```typescript
{
  users: Array<{
    id: string;
    email: string;
    name?: string;
    role: 'admin' | 'broker' | 'viewer';
    createdAt: string;
    lastLogin?: string;
  }>;
  total: number;
}
```

## 🔐 Autenticación

### AWS Cognito Integration

#### 1. Login
```typescript
import { Auth } from 'aws-amplify';

const signIn = async (email: string, password: string) => {
  try {
    const user = await Auth.signIn(email, password);
    return user;
  } catch (error) {
    console.error('Error signing in', error);
    throw error;
  }
};
```

#### 2. Obtener JWT Token
```typescript
const getJwtToken = async (): Promise<string> => {
  try {
    const session = await Auth.currentSession();
    return session.getIdToken().getJwtToken();
  } catch (error) {
    console.error('Error getting JWT token', error);
    throw error;
  }
};
```

#### 3. Verificar Autenticación
```typescript
const checkAuth = async () => {
  try {
    const user = await Auth.currentAuthenticatedUser();
    return user;
  } catch (error) {
    return null;
  }
};
```

## ⚠️ Manejo de Errores

### Códigos de Error Comunes

#### 400 - Bad Request
```typescript
{
  error: "Invalid request parameters",
  details: "Missing required field: title"
}
```

#### 401 - Unauthorized
```typescript
{
  error: "Authentication required",
  details: "Invalid or expired JWT token"
}
```

#### 403 - Forbidden
```typescript
{
  error: "Access denied",
  details: "Insufficient permissions for this operation"
}
```

#### 404 - Not Found
```typescript
{
  error: "Resource not found",
  details: "Property with ID 'abc123' does not exist"
}
```

#### 500 - Internal Server Error
```typescript
{
  error: "Internal server error",
  details: "An unexpected error occurred"
}
```

### Manejo en Frontend

```typescript
const handleApiError = (error: any) => {
  if (error.response) {
    // Error con respuesta del servidor
    const { status, data } = error.response;
    
    switch (status) {
      case 401:
        // Redirigir a login
        window.location.href = '/login';
        break;
      case 403:
        toast.error('No tienes permisos para esta acción');
        break;
      case 404:
        toast.error('Recurso no encontrado');
        break;
      case 500:
        toast.error('Error interno del servidor');
        break;
      default:
        toast.error(data?.error || 'Error desconocido');
    }
  } else if (error.request) {
    // Error de red
    toast.error('Error de conexión');
  } else {
    // Otro tipo de error
    toast.error('Error inesperado');
  }
};
```

## 🔄 Rate Limiting

### Límites por API
- **Properties API**: 100 requests/minuto
- **Leads API**: 50 requests/minuto  
- **AI API**: 10 requests/minuto
- **Brokers API**: 50 requests/minuto
- **Users API**: 20 requests/minuto

### Headers de Rate Limiting
```http
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640995200
```

## 🧪 Testing de APIs

### Usando curl

```bash
# Test de conectividad
curl -I https://a9jxvx1to6.execute-api.us-east-1.amazonaws.com/dev/properties

# Crear propiedad (requiere JWT)
curl -X POST https://a9jxvx1to6.execute-api.us-east-1.amazonaws.com/dev/properties \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{
    "title": "Casa de Prueba",
    "propertyType": "casa",
    "salePrice": 200000000
  }'

# Crear lead
curl -X POST https://8yinggkqqe.execute-api.us-east-1.amazonaws.com/dev/leads \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Juan Pérez",
    "email": "juan@email.com",
    "message": "Interesado en propiedades",
    "leadType": "contact"
  }'
```

### Usando Postman

1. Importar collection con las URLs base
2. Configurar variables de entorno:
   - `baseUrl`: URL de la API
   - `jwtToken`: Token de autenticación
3. Crear requests para cada endpoint

---

## 📞 Soporte

Para problemas con las APIs:
- **Email**: desarrollo@inmobiliariahod.com
- **Logs**: AWS CloudWatch
- **Monitoreo**: AWS X-Ray (si configurado)

---

**Última actualización**: Febrero 2026