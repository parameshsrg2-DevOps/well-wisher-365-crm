export const LEAD_STATUSES = ['new', 'contacted', 'qualified', 'quoted', 'won', 'lost'] as const;
export const LEAD_SOURCES = ['website', 'whatsapp', 'call', 'referral', 'pest-buddy', 'pricing-calculator'] as const;

export const SERVICE_CATEGORIES: {
  id: string;
  name: string;
  code: string;
  basePrice: number;
  colors: string[];
}[] = [
  { id: 'termit-pre', name: 'Termite Control (Pre-Construction)', code: 'TERM-PRE', basePrice: 3500, colors: ['#002F47', '#299B40'] },
  { id: 'termit-post', name: 'Termite Control (Post-Construction)', code: 'TERM-POST', basePrice: 4500, colors: ['#002F47', '#299B40'] },
  { id: 'cockroach', name: 'Cockroach Control', code: 'COCKROACH', basePrice: 1500, colors: ['#002F47', '#E00025'] },
  { id: 'bedbug', name: 'Bed Bug Control', code: 'BEDBUG', basePrice: 3000, colors: ['#002F47', '#E00025'] },
  { id: 'mosquito', name: 'Mosquito Control', code: 'MOSQUITO', basePrice: 2000, colors: ['#002F47', '#299B40'] },
  { id: 'rodent', name: 'Rodent Control', code: 'RODENT', basePrice: 1800, colors: ['#002F47', '#299B40'] },
  { id: 'wood-borer', name: 'Wood Borer Control', code: 'WOOD-BORER', basePrice: 2500, colors: ['#002F47', '#E00025'] },
  { id: 'disinfection', name: 'General Disinfection', code: 'DISINFECT', basePrice: 1200, colors: ['#002F47', '#299B40'] },
];

export const SECTORS: {
  id: string;
  name: string;
  code: string;
}[] = [
  { id: 'pre-construction', name: 'Pre & Post Construction', code: 'PC' },
  { id: 'offices', name: 'Offices & Commercial Buildings', code: 'OC' },
  { id: 'warehouses', name: 'Warehouses & Storage Facilities', code: 'WS' },
  { id: 'factories', name: 'Factories & Manufacturing Units', code: 'FM' },
  { id: 'hospitals', name: 'Hospitals, Clinics & Healthcare', code: 'HC' },
  { id: 'schools', name: 'Schools, Colleges & Educational', code: 'SE' },
  { id: 'resorts', name: 'Resorts, Spas & Event Venues', code: 'RV' },
  { id: 'cold-storage', name: 'Cold Storage & Food Processing', code: 'CF' },
  { id: 'pharma', name: 'Pharmaceutical & Chemical Plants', code: 'PC-P' },
  { id: 'malls', name: 'Shopping Malls & Retail Outlets', code: 'SM' },
  { id: 'restaurants', name: 'Restaurants, Hotels & Cafes', code: 'RH' },
  { id: 'other', name: 'Other Sectors', code: 'OS' },
];

export const HYDERABAD_LOCALITIES = [
  'Ameerpet', 'Banjara Hills', 'Begumpet', 'Bowenpally', 'Charminar',
  'Dilsukhnagar', 'Gachibowli', 'Habsiguda', 'Hitech City', 'Jubilee Hills',
  'KPHB', 'Kukatpally', 'Madhapur', 'Mehdipatnam', 'Miyapur',
  'Nagole', 'Paradise', 'Secunderabad', 'Tolichowki', 'Uppal'
];