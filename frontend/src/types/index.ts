export interface User {
  id: string;
  email: string;
  full_name: string;
  role: 'admin' | 'manager' | 'technician' | 'sales' | 'accountant';
  avatar_url?: string;
  phone?: string;
  created_at: string;
  updated_at: string;
}

export interface Lead {
  id: string;
  source: 'website' | 'whatsapp' | 'call' | 'referral' | 'pest-buddy' | 'pricing-calculator';
  status: 'new' | 'contacted' | 'qualified' | 'quoted' | 'won' | 'lost';
  customer: string;  // Customer ID
  service_interests?: ServiceCategory[];
  property_type?: 'home' | 'office' | 'commercial';
  area?: string;  // Hyderabad locality
  preferred_timeframe?: string;
  budget_min?: number;
  budget_max?: number;
  tags?: string[];
  metadata?: Record<string, any>;
  created_at: string;
  updated_at: string;
  assigned_to?: string;
}

export interface Address {
  id: string;
  line1: string;
  line2?: string;
  locality: string;  // Hyderabad area
  city: string;
  state: string;
  pincode: string;
  landmark?: string;
  latitude?: number;
  longitude?: number;
  is_primary: boolean;
}

export interface Property {
  id: string;
  customer_id: string;
  address_id?: string;
  name?: string;
  property_type: 'home' | 'office' | 'commercial';
  area?: string;
  bhk?: 1 | 2 | 3 | 4 | 5;
  constructed_area?: number;
  built_up_area?: number;
  carpet_area?: number;
  created_at: string;
  updated_at: string;
}

export interface Communication {
  id: string;
  customer_id: string;
  channel: 'call' | 'whatsapp' | 'email' | 'sms';
  direction: 'incoming' | 'outgoing';
  subject?: string;
  content: string;
  timestamp: string;
  duration?: number;
  agent_id?: string;
  read: boolean;
  follow_up_required: boolean;
  follow_up_at?: string;
}

export interface PropertyDetails {
  property_type: 'home' | 'office' | 'commercial';
  area: string;
  bhk?: 1 | 2 | 3 | 4 | 5;
  constructed_area?: number;
  built_up_area?: number;
  carpet_area?: number;
  floors?: number;
  rooms?: number;
  bathroom?: number;
  balcony?: number;
  garden?: boolean;
  parking?: boolean;
  compound_fence?: boolean;
  security_system?: string;
}

export interface Feedback {
  rating: number;
  comments?: string;
  cleaned_by?: string;
  chemical_used?: string;
  issues_encountered?: string;
  follow_up_required?: boolean;
}

export interface WeeklySchedule {
  monday: string[];
  tuesday: string[];
  wednesday: string[];
  thursday: string[];
  friday: string[];
  saturday: string[];
  sunday: string[];
}

export interface Certification {
  id: string;
  name: string;
  issuing_authority: string;
  certificate_number?: string;
  valid_from: string;
  valid_until: string;
  issued_at?: string;
}

export interface InvoiceItem {
  id: string;
  description: string;
  quantity: number;
  rate: number;
  tax_rate: number;
  amount: number;
  tax_amount: number;
  total: number;
}

export interface Customer {
  id: string;
  firstName?: string;
  lastName?: string;
  name: string;  // Full name for backwards compatibility
  phone: string;
  email?: string;
  alt_phone?: string;
  company_name?: string;
  fullName?: string;  // Computed from firstName + lastName
  initialLetter?: string;  // First letter of fullName
  addresses: Address[];
  properties: Property[];
  service_history: ServiceRecord[];
  contracts: Contract[];
  payment_history: Payment[];
  communication_log: Communication[];
  preferences: CustomerPreferences;
  lifetime_value: number;
  status: 'active' | 'inactive' | 'blocked';
  assigned_technician?: any;
  created_at: string;
  updated_at: string;
}

export interface ServiceRecord {
  id: string;
  customer_id: string;
  lead_id?: string;
  service_type: ServiceCategory;
  sector: SectorType;
  property_details: PropertyDetails;
  bhk_size?: 1 | 2 | 3 | 4 | 5;
  scheduled_at: string;
  started_at?: string;
  completed_at?: string;
  technician_ids: string[];
  status: 'scheduled' | 'in-progress' | 'completed' | 'cancelled' | 'rescheduled';
  checklist: ChecklistItem[];
  materials_used: MaterialUsage[];
  before_photos: string[];
  after_photos: string[];
  customer_feedback?: Feedback;
  invoice_id?: string;
  warranty_expires?: string;
  notes?: string;
  created_at: string;
  updated_at: string;
}

export interface Technician {
  id: string;
  user_id: string;
  employee_id: string;
  skills: ServiceCategory[];
  sectors_covered: SectorType[];
  current_location?: GeoPoint;
  availability: WeeklySchedule;
  max_daily_jobs: number;
  rating: number;
  completed_jobs: number;
  certifications: Certification[];
  status: 'available' | 'busy' | 'on-leave' | 'offline';
}

export interface Invoice {
  id: string;
  invoice_number: string;
  customer_id: string;
  service_record_id: string;
  items: InvoiceItem[];
  subtotal: number;
  cgst: number;
  sgst: number;
  igst: number;
  discount: number;
  total: number;
  status: 'draft' | 'sent' | 'paid' | 'partial' | 'overdue' | 'cancelled';
  payment_method?: string;
  paid_amount: number;
  due_date: string;
  paid_at?: string;
  razorpay_order_id?: string;
  razorpay_payment_id?: string;
  notes?: string;
  created_at: string;
  updated_at: string;
}

export interface Payment {
  id: string;
  invoice_id: string;
  amount: number;
  method: string;
  reference_number?: string;
  status: 'completed' | 'pending' | 'failed';
  paid_at?: string;
}

export interface Contract {
  id: string;
  customer_id: string;
  service_category_id: string;
  property_id: string;
  frequency: 'monthly' | 'quarterly' | 'half-yearly' | 'yearly';
  start_date: string;
  end_date?: string;
  auto_renew: boolean;
  amount: number;
  terms?: string;
  status: 'active' | 'expired' | 'cancelled';
  created_at: string;
}

export interface InventoryItem {
  id: string;
  sku: string;
  name: string;
  category: string;
  unit: string;
  hsn_code: string;
  cost_price: number;
  sale_price: number;
  current_stock: number;
  reorder_point: number;
  supplier_id?: string;
}

export interface GeoPoint {
  latitude: number;
  longitude: number;
}

export interface MaterialUsage {
  id: string;
  item_id: string;
  quantity: number;
  unit: string;
}

export interface ChecklistItem {
  id: string;
  title: string;
  completed: boolean;
  assigned_to?: string;
}

export interface CustomerPreferences {
  preferred_contact_method: 'whatsapp' | 'call' | 'email';
  preferred_time: string;
  notification_frequency: 'immediate' | 'daily' | 'weekly';
  receive_promotions: boolean;
}

export interface ServiceCategory {
  id: string;
  name: string;
  code: string;
  description: string;
  base_price: number;
  additional_charges: AdditionalCharge[];
  color?: string;
}

export interface AdditionalCharge {
  id: string;
  name: string;
  percentage_or_fixed: 'percentage' | 'fixed';
  value: number;
  applicable_for?: string[];
}

export interface SectorType {
  id: string;
  name: string;
  code: string;
  description: string;
}

export interface Quote {
  id: string;
  customer_id: string;
  service_record_id?: string;
  items: QuoteItem[];
  total_amount: number;
  valid_until: string;
  status: 'draft' | 'sent' | 'accepted' | 'rejected';
  notes?: string;
  created_at: string;
  created_by: string;
}

export interface QuoteItem {
  id: string;
  service_type: ServiceCategory;
  bhk_size?: 1 | 2 | 3 | 4 | 5;
  quantity: number;
  rate: number;
  amount: number;
}

export interface Notification {
  id: string;
  user_id: string;
  type: 'lead' | 'service' | 'invoice' | 'reminder' | 'system';
  title: string;
  message: string;
  read: boolean;
  created_at: string;
  action_url?: string;
}

export interface BackgroundJob {
  id: string;
  type: string;
  status: 'pending' | 'processing' | 'completed' | 'failed';
  progress: number;
  message?: string;
  result?: any;
  created_at: string;
  completed_at?: string;
}