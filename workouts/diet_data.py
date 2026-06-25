# ─── Comprehensive Diet Plan Data ─────────────────────────────────────────────
# Each meal has a primary item + 2 alternatives
# Nutritional values are per serving (approximate)

DIET_PLANS = {
    'veg': {
        'label': 'Vegetarian',
        'emoji': '🌿',
        'color': 'emerald',
        'meals': [
            {
                'meal_name': 'Breakfast',
                'meal_time': '7:00 – 8:30 AM',
                'emoji': '☀️',
                'primary': {
                    'name': 'Oatmeal with Berries & Almonds',
                    'emoji': '🥣',
                    'description': 'Rolled oats cooked in low-fat milk, topped with mixed berries, honey and almonds.',
                    'serving': '1 bowl (350g)',
                    'calories': 385, 'protein': 14, 'carbs': 58, 'fat': 10, 'fiber': 8,
                    'best_for': ['Fat Loss', 'General Fitness', 'Endurance'],
                    'vitamins': {
                        'Vitamin B1 (Thiamine)': {'pct': 28, 'amount': '0.34 mg'},
                        'Vitamin B6': {'pct': 12, 'amount': '0.15 mg'},
                        'Vitamin C': {'pct': 22, 'amount': '13 mg'},
                        'Vitamin E': {'pct': 18, 'amount': '2.7 mg'},
                        'Folate (B9)': {'pct': 10, 'amount': '40 mcg'},
                    },
                    'minerals': {
                        'Iron': {'pct': 20, 'amount': '3.6 mg'},
                        'Magnesium': {'pct': 24, 'amount': '96 mg'},
                        'Zinc': {'pct': 14, 'amount': '2.1 mg'},
                        'Calcium': {'pct': 18, 'amount': '180 mg'},
                        'Potassium': {'pct': 12, 'amount': '420 mg'},
                        'Phosphorus': {'pct': 22, 'amount': '264 mg'},
                    },
                },
                'alternatives': [
                    {
                        'name': 'Vegetable Poha with Peanuts',
                        'emoji': '🍚',
                        'description': 'Flattened rice sautéed with mustard seeds, onion, peas, carrot and roasted peanuts.',
                        'serving': '1 plate (300g)',
                        'calories': 340, 'protein': 10, 'carbs': 55, 'fat': 8, 'fiber': 5,
                        'best_for': ['General Fitness', 'Endurance'],
                        'vitamins': {
                            'Vitamin B1 (Thiamine)': {'pct': 22, 'amount': '0.26 mg'},
                            'Vitamin C': {'pct': 30, 'amount': '18 mg'},
                            'Vitamin B6': {'pct': 10, 'amount': '0.12 mg'},
                            'Niacin (B3)': {'pct': 15, 'amount': '3 mg'},
                            'Folate (B9)': {'pct': 12, 'amount': '48 mcg'},
                        },
                        'minerals': {
                            'Iron': {'pct': 18, 'amount': '3.2 mg'},
                            'Magnesium': {'pct': 16, 'amount': '64 mg'},
                            'Potassium': {'pct': 14, 'amount': '490 mg'},
                            'Calcium': {'pct': 8, 'amount': '80 mg'},
                            'Zinc': {'pct': 8, 'amount': '1.2 mg'},
                            'Phosphorus': {'pct': 14, 'amount': '168 mg'},
                        },
                    },
                    {
                        'name': 'Greek Yogurt Smoothie Bowl',
                        'emoji': '🥤',
                        'description': 'Blended Greek yogurt with banana, spinach, topped with granola, chia seeds and kiwi.',
                        'serving': '1 bowl (350g)',
                        'calories': 360, 'protein': 18, 'carbs': 52, 'fat': 7, 'fiber': 6,
                        'best_for': ['Muscle Gain', 'Fat Loss'],
                        'vitamins': {
                            'Vitamin C': {'pct': 85, 'amount': '51 mg'},
                            'Vitamin B12': {'pct': 22, 'amount': '0.54 mcg'},
                            'Vitamin A': {'pct': 35, 'amount': '280 mcg RAE'},
                            'Vitamin K': {'pct': 120, 'amount': '144 mcg'},
                            'Folate (B9)': {'pct': 28, 'amount': '112 mcg'},
                        },
                        'minerals': {
                            'Calcium': {'pct': 30, 'amount': '300 mg'},
                            'Potassium': {'pct': 22, 'amount': '770 mg'},
                            'Magnesium': {'pct': 18, 'amount': '72 mg'},
                            'Iron': {'pct': 12, 'amount': '2.2 mg'},
                            'Zinc': {'pct': 16, 'amount': '2.4 mg'},
                            'Phosphorus': {'pct': 26, 'amount': '312 mg'},
                        },
                    },
                ],
            },
            {
                'meal_name': 'Mid-Morning Snack',
                'meal_time': '10:30 – 11:00 AM',
                'emoji': '🍎',
                'primary': {
                    'name': 'Mixed Fruit Bowl with Flaxseeds',
                    'emoji': '🍓',
                    'description': 'Seasonal fruits (apple, papaya, guava, pomegranate) with 1 tbsp flaxseeds.',
                    'serving': '1 bowl (250g)',
                    'calories': 195, 'protein': 4, 'carbs': 42, 'fat': 4, 'fiber': 7,
                    'best_for': ['All Goals'],
                    'vitamins': {
                        'Vitamin C': {'pct': 95, 'amount': '57 mg'},
                        'Vitamin A': {'pct': 25, 'amount': '200 mcg RAE'},
                        'Vitamin K': {'pct': 18, 'amount': '21.6 mcg'},
                        'Folate (B9)': {'pct': 20, 'amount': '80 mcg'},
                        'Vitamin B6': {'pct': 12, 'amount': '0.14 mg'},
                    },
                    'minerals': {
                        'Potassium': {'pct': 18, 'amount': '630 mg'},
                        'Magnesium': {'pct': 12, 'amount': '48 mg'},
                        'Iron': {'pct': 8, 'amount': '1.4 mg'},
                        'Calcium': {'pct': 6, 'amount': '60 mg'},
                        'Zinc': {'pct': 6, 'amount': '0.9 mg'},
                        'Phosphorus': {'pct': 10, 'amount': '120 mg'},
                    },
                },
                'alternatives': [
                    {
                        'name': 'Roasted Mixed Nuts & Seeds',
                        'emoji': '🥜',
                        'description': 'Almonds, walnuts, cashews, pumpkin seeds and sunflower seeds — lightly roasted.',
                        'serving': '30g mix',
                        'calories': 185, 'protein': 6, 'carbs': 8, 'fat': 16, 'fiber': 2,
                        'best_for': ['Muscle Gain', 'Strength', 'Keto'],
                        'vitamins': {
                            'Vitamin E': {'pct': 40, 'amount': '6 mg'},
                            'Niacin (B3)': {'pct': 12, 'amount': '2.4 mg'},
                            'Folate (B9)': {'pct': 6, 'amount': '24 mcg'},
                            'Vitamin B6': {'pct': 8, 'amount': '0.1 mg'},
                            'Vitamin K': {'pct': 4, 'amount': '4.8 mcg'},
                        },
                        'minerals': {
                            'Magnesium': {'pct': 22, 'amount': '88 mg'},
                            'Zinc': {'pct': 20, 'amount': '3 mg'},
                            'Phosphorus': {'pct': 30, 'amount': '360 mg'},
                            'Potassium': {'pct': 14, 'amount': '490 mg'},
                            'Iron': {'pct': 12, 'amount': '2.2 mg'},
                            'Calcium': {'pct': 8, 'amount': '80 mg'},
                        },
                    },
                    {
                        'name': 'Masala Sprouts Chaat',
                        'emoji': '🌱',
                        'description': 'Moong and chana sprouts with tomato, cucumber, lemon, chaat masala and coriander.',
                        'serving': '1 bowl (200g)',
                        'calories': 165, 'protein': 10, 'carbs': 28, 'fat': 2, 'fiber': 6,
                        'best_for': ['Fat Loss', 'General Fitness'],
                        'vitamins': {
                            'Vitamin C': {'pct': 30, 'amount': '18 mg'},
                            'Folate (B9)': {'pct': 45, 'amount': '180 mcg'},
                            'Vitamin K': {'pct': 28, 'amount': '33.6 mcg'},
                            'Vitamin B6': {'pct': 14, 'amount': '0.17 mg'},
                            'Vitamin A': {'pct': 10, 'amount': '80 mcg RAE'},
                        },
                        'minerals': {
                            'Iron': {'pct': 22, 'amount': '4 mg'},
                            'Magnesium': {'pct': 18, 'amount': '72 mg'},
                            'Zinc': {'pct': 12, 'amount': '1.8 mg'},
                            'Potassium': {'pct': 16, 'amount': '560 mg'},
                            'Calcium': {'pct': 10, 'amount': '100 mg'},
                            'Phosphorus': {'pct': 20, 'amount': '240 mg'},
                        },
                    },
                ],
            },
            {
                'meal_name': 'Lunch',
                'meal_time': '1:00 – 2:00 PM',
                'emoji': '🌞',
                'primary': {
                    'name': 'Dal Makhani + Brown Rice + Sabzi',
                    'emoji': '🍛',
                    'description': 'Slow-cooked black lentils in tomato-cream base, with 1 cup brown rice and seasonal vegetable curry.',
                    'serving': 'Full plate (550g)',
                    'calories': 620, 'protein': 24, 'carbs': 95, 'fat': 14, 'fiber': 14,
                    'best_for': ['Muscle Gain', 'Strength', 'General Fitness'],
                    'vitamins': {
                        'Folate (B9)': {'pct': 55, 'amount': '220 mcg'},
                        'Vitamin B1 (Thiamine)': {'pct': 32, 'amount': '0.38 mg'},
                        'Vitamin B6': {'pct': 22, 'amount': '0.26 mg'},
                        'Vitamin A': {'pct': 30, 'amount': '240 mcg RAE'},
                        'Vitamin C': {'pct': 25, 'amount': '15 mg'},
                        'Niacin (B3)': {'pct': 18, 'amount': '3.6 mg'},
                    },
                    'minerals': {
                        'Iron': {'pct': 40, 'amount': '7.2 mg'},
                        'Magnesium': {'pct': 30, 'amount': '120 mg'},
                        'Potassium': {'pct': 28, 'amount': '980 mg'},
                        'Zinc': {'pct': 22, 'amount': '3.3 mg'},
                        'Calcium': {'pct': 20, 'amount': '200 mg'},
                        'Phosphorus': {'pct': 35, 'amount': '420 mg'},
                    },
                },
                'alternatives': [
                    {
                        'name': 'Quinoa Power Bowl with Chickpeas',
                        'emoji': '🥗',
                        'description': 'Cooked quinoa with roasted chickpeas, avocado, spinach, cucumber, lemon-tahini dressing.',
                        'serving': '1 bowl (450g)',
                        'calories': 560, 'protein': 22, 'carbs': 72, 'fat': 18, 'fiber': 12,
                        'best_for': ['Fat Loss', 'Endurance', 'General Fitness'],
                        'vitamins': {
                            'Folate (B9)': {'pct': 48, 'amount': '192 mcg'},
                            'Vitamin C': {'pct': 55, 'amount': '33 mg'},
                            'Vitamin K': {'pct': 180, 'amount': '216 mcg'},
                            'Vitamin E': {'pct': 22, 'amount': '3.3 mg'},
                            'Vitamin B6': {'pct': 28, 'amount': '0.34 mg'},
                            'Vitamin A': {'pct': 35, 'amount': '280 mcg RAE'},
                        },
                        'minerals': {
                            'Iron': {'pct': 30, 'amount': '5.4 mg'},
                            'Magnesium': {'pct': 38, 'amount': '152 mg'},
                            'Phosphorus': {'pct': 40, 'amount': '480 mg'},
                            'Zinc': {'pct': 18, 'amount': '2.7 mg'},
                            'Potassium': {'pct': 32, 'amount': '1120 mg'},
                            'Calcium': {'pct': 15, 'amount': '150 mg'},
                        },
                    },
                    {
                        'name': '3 Chapati + Paneer Bhurji + Curd',
                        'emoji': '🫓',
                        'description': 'Whole wheat chapati with scrambled cottage cheese (paneer bhurji) and 1 cup low-fat yogurt.',
                        'serving': 'Full meal (500g)',
                        'calories': 580, 'protein': 28, 'carbs': 80, 'fat': 16, 'fiber': 8,
                        'best_for': ['Muscle Gain', 'Strength'],
                        'vitamins': {
                            'Vitamin B12': {'pct': 18, 'amount': '0.44 mcg'},
                            'Vitamin B2 (Riboflavin)': {'pct': 25, 'amount': '0.3 mg'},
                            'Vitamin D': {'pct': 8, 'amount': '0.64 mcg'},
                            'Vitamin A': {'pct': 20, 'amount': '160 mcg RAE'},
                            'Folate (B9)': {'pct': 22, 'amount': '88 mcg'},
                            'Niacin (B3)': {'pct': 15, 'amount': '3 mg'},
                        },
                        'minerals': {
                            'Calcium': {'pct': 38, 'amount': '380 mg'},
                            'Phosphorus': {'pct': 35, 'amount': '420 mg'},
                            'Iron': {'pct': 22, 'amount': '4 mg'},
                            'Zinc': {'pct': 20, 'amount': '3 mg'},
                            'Magnesium': {'pct': 22, 'amount': '88 mg'},
                            'Potassium': {'pct': 20, 'amount': '700 mg'},
                        },
                    },
                ],
            },
            {
                'meal_name': 'Evening Snack',
                'meal_time': '4:30 – 5:00 PM',
                'emoji': '⚡',
                'primary': {
                    'name': 'Roasted Makhana with Masala Chai',
                    'emoji': '🧆',
                    'description': 'Fox nuts roasted in ghee with rock salt and spices + 1 cup low-sugar ginger-cardamom chai.',
                    'serving': '1 bowl + 1 cup (200g)',
                    'calories': 210, 'protein': 6, 'carbs': 32, 'fat': 6, 'fiber': 3,
                    'best_for': ['Fat Loss', 'General Fitness'],
                    'vitamins': {
                        'Vitamin B2 (Riboflavin)': {'pct': 8, 'amount': '0.1 mg'},
                        'Niacin (B3)': {'pct': 6, 'amount': '1.2 mg'},
                        'Folate (B9)': {'pct': 4, 'amount': '16 mcg'},
                        'Vitamin B6': {'pct': 4, 'amount': '0.05 mg'},
                        'Vitamin E': {'pct': 5, 'amount': '0.75 mg'},
                    },
                    'minerals': {
                        'Calcium': {'pct': 22, 'amount': '220 mg'},
                        'Phosphorus': {'pct': 18, 'amount': '216 mg'},
                        'Magnesium': {'pct': 14, 'amount': '56 mg'},
                        'Iron': {'pct': 12, 'amount': '2.2 mg'},
                        'Potassium': {'pct': 8, 'amount': '280 mg'},
                        'Zinc': {'pct': 6, 'amount': '0.9 mg'},
                    },
                },
                'alternatives': [
                    {
                        'name': 'Hummus with Veggie Sticks',
                        'emoji': '🫘',
                        'description': 'Homemade chickpea hummus with carrot, cucumber, celery and bell pepper sticks.',
                        'serving': '1 bowl + sticks (220g)',
                        'calories': 220, 'protein': 8, 'carbs': 24, 'fat': 10, 'fiber': 7,
                        'best_for': ['Fat Loss', 'Endurance'],
                        'vitamins': {
                            'Folate (B9)': {'pct': 20, 'amount': '80 mcg'},
                            'Vitamin C': {'pct': 60, 'amount': '36 mg'},
                            'Vitamin A': {'pct': 40, 'amount': '320 mcg RAE'},
                            'Vitamin K': {'pct': 25, 'amount': '30 mcg'},
                            'Vitamin E': {'pct': 12, 'amount': '1.8 mg'},
                        },
                        'minerals': {
                            'Iron': {'pct': 18, 'amount': '3.2 mg'},
                            'Magnesium': {'pct': 14, 'amount': '56 mg'},
                            'Zinc': {'pct': 10, 'amount': '1.5 mg'},
                            'Potassium': {'pct': 18, 'amount': '630 mg'},
                            'Calcium': {'pct': 8, 'amount': '80 mg'},
                            'Phosphorus': {'pct': 20, 'amount': '240 mg'},
                        },
                    },
                    {
                        'name': 'Banana Peanut Butter Toast',
                        'emoji': '🍌',
                        'description': 'Whole wheat toast with 1.5 tbsp natural peanut butter and half banana slices.',
                        'serving': '1 toast + toppings (180g)',
                        'calories': 290, 'protein': 10, 'carbs': 36, 'fat': 12, 'fiber': 5,
                        'best_for': ['Muscle Gain', 'Strength', 'Pre-workout'],
                        'vitamins': {
                            'Vitamin B6': {'pct': 20, 'amount': '0.24 mg'},
                            'Niacin (B3)': {'pct': 22, 'amount': '4.4 mg'},
                            'Vitamin E': {'pct': 15, 'amount': '2.25 mg'},
                            'Folate (B9)': {'pct': 8, 'amount': '32 mcg'},
                            'Vitamin B1 (Thiamine)': {'pct': 12, 'amount': '0.14 mg'},
                        },
                        'minerals': {
                            'Magnesium': {'pct': 20, 'amount': '80 mg'},
                            'Potassium': {'pct': 22, 'amount': '770 mg'},
                            'Phosphorus': {'pct': 18, 'amount': '216 mg'},
                            'Iron': {'pct': 8, 'amount': '1.4 mg'},
                            'Zinc': {'pct': 8, 'amount': '1.2 mg'},
                            'Calcium': {'pct': 6, 'amount': '60 mg'},
                        },
                    },
                ],
            },
            {
                'meal_name': 'Dinner',
                'meal_time': '7:30 – 9:00 PM',
                'emoji': '🌙',
                'primary': {
                    'name': 'Palak Paneer + 2 Chapati + Salad',
                    'emoji': '🥘',
                    'description': 'Spinach-based cottage cheese curry (low cream), 2 whole wheat chapati, cucumber-tomato salad.',
                    'serving': 'Full meal (500g)',
                    'calories': 540, 'protein': 26, 'carbs': 62, 'fat': 18, 'fiber': 10,
                    'best_for': ['Muscle Gain', 'Strength', 'General Fitness'],
                    'vitamins': {
                        'Vitamin K': {'pct': 280, 'amount': '336 mcg'},
                        'Vitamin A': {'pct': 95, 'amount': '760 mcg RAE'},
                        'Vitamin C': {'pct': 50, 'amount': '30 mg'},
                        'Vitamin B12': {'pct': 15, 'amount': '0.37 mcg'},
                        'Folate (B9)': {'pct': 50, 'amount': '200 mcg'},
                        'Vitamin E': {'pct': 20, 'amount': '3 mg'},
                    },
                    'minerals': {
                        'Calcium': {'pct': 45, 'amount': '450 mg'},
                        'Iron': {'pct': 38, 'amount': '6.8 mg'},
                        'Magnesium': {'pct': 30, 'amount': '120 mg'},
                        'Potassium': {'pct': 24, 'amount': '840 mg'},
                        'Zinc': {'pct': 18, 'amount': '2.7 mg'},
                        'Phosphorus': {'pct': 32, 'amount': '384 mg'},
                    },
                },
                'alternatives': [
                    {
                        'name': 'Tofu & Vegetable Stir-fry + Brown Rice',
                        'emoji': '🥦',
                        'description': 'Firm tofu stir-fried with broccoli, bell pepper, snap peas in soy-ginger sauce, with ¾ cup brown rice.',
                        'serving': 'Full plate (480g)',
                        'calories': 490, 'protein': 22, 'carbs': 60, 'fat': 14, 'fiber': 8,
                        'best_for': ['Fat Loss', 'Endurance', 'General Fitness'],
                        'vitamins': {
                            'Vitamin C': {'pct': 120, 'amount': '72 mg'},
                            'Vitamin K': {'pct': 150, 'amount': '180 mcg'},
                            'Vitamin B6': {'pct': 25, 'amount': '0.3 mg'},
                            'Folate (B9)': {'pct': 30, 'amount': '120 mcg'},
                            'Vitamin E': {'pct': 15, 'amount': '2.25 mg'},
                            'Vitamin B1 (Thiamine)': {'pct': 18, 'amount': '0.22 mg'},
                        },
                        'minerals': {
                            'Calcium': {'pct': 35, 'amount': '350 mg'},
                            'Iron': {'pct': 28, 'amount': '5 mg'},
                            'Magnesium': {'pct': 26, 'amount': '104 mg'},
                            'Potassium': {'pct': 28, 'amount': '980 mg'},
                            'Zinc': {'pct': 14, 'amount': '2.1 mg'},
                            'Phosphorus': {'pct': 28, 'amount': '336 mg'},
                        },
                    },
                    {
                        'name': 'Moong Dal Soup + Vegetable Khichdi',
                        'emoji': '🍲',
                        'description': 'Light moong dal soup + one-pot khichdi (rice + moong dal + mixed veggies) with low-fat curd.',
                        'serving': 'Full meal (520g)',
                        'calories': 480, 'protein': 20, 'carbs': 80, 'fat': 8, 'fiber': 12,
                        'best_for': ['Fat Loss', 'Recovery', 'General Fitness'],
                        'vitamins': {
                            'Folate (B9)': {'pct': 60, 'amount': '240 mcg'},
                            'Vitamin A': {'pct': 45, 'amount': '360 mcg RAE'},
                            'Vitamin C': {'pct': 20, 'amount': '12 mg'},
                            'Vitamin B1 (Thiamine)': {'pct': 30, 'amount': '0.36 mg'},
                            'Vitamin B6': {'pct': 18, 'amount': '0.22 mg'},
                            'Vitamin K': {'pct': 40, 'amount': '48 mcg'},
                        },
                        'minerals': {
                            'Iron': {'pct': 35, 'amount': '6.3 mg'},
                            'Magnesium': {'pct': 28, 'amount': '112 mg'},
                            'Potassium': {'pct': 30, 'amount': '1050 mg'},
                            'Zinc': {'pct': 16, 'amount': '2.4 mg'},
                            'Calcium': {'pct': 18, 'amount': '180 mg'},
                            'Phosphorus': {'pct': 30, 'amount': '360 mg'},
                        },
                    },
                ],
            },
        ],
    },

    'nonveg': {
        'label': 'Non-Vegetarian',
        'emoji': '🍗',
        'color': 'amber',
        'meals': [
            {
                'meal_name': 'Breakfast',
                'meal_time': '7:00 – 8:30 AM',
                'emoji': '☀️',
                'primary': {
                    'name': 'Scrambled Eggs + Whole Wheat Toast',
                    'emoji': '🍳',
                    'description': '3 scrambled eggs with spinach, tomato and herbs + 2 slices whole wheat toast + 1 orange.',
                    'serving': '1 plate (380g)',
                    'calories': 420, 'protein': 28, 'carbs': 36, 'fat': 18, 'fiber': 5,
                    'best_for': ['Muscle Gain', 'Strength', 'Fat Loss'],
                    'vitamins': {
                        'Vitamin B12': {'pct': 55, 'amount': '1.35 mcg'},
                        'Vitamin D': {'pct': 20, 'amount': '1.6 mcg'},
                        'Vitamin A': {'pct': 30, 'amount': '240 mcg RAE'},
                        'Vitamin B2 (Riboflavin)': {'pct': 38, 'amount': '0.46 mg'},
                        'Folate (B9)': {'pct': 20, 'amount': '80 mcg'},
                        'Vitamin C': {'pct': 55, 'amount': '33 mg'},
                    },
                    'minerals': {
                        'Phosphorus': {'pct': 35, 'amount': '420 mg'},
                        'Selenium': {'pct': 55, 'amount': '38.5 mcg'},
                        'Zinc': {'pct': 20, 'amount': '3 mg'},
                        'Iron': {'pct': 18, 'amount': '3.2 mg'},
                        'Calcium': {'pct': 12, 'amount': '120 mg'},
                        'Potassium': {'pct': 18, 'amount': '630 mg'},
                    },
                },
                'alternatives': [
                    {
                        'name': 'Chicken Omelette Wrap',
                        'emoji': '🌯',
                        'description': '2-egg omelette with shredded chicken breast, bell pepper, onion in a whole wheat wrap.',
                        'serving': '1 wrap (300g)',
                        'calories': 440, 'protein': 38, 'carbs': 30, 'fat': 16, 'fiber': 4,
                        'best_for': ['Muscle Gain', 'Strength'],
                        'vitamins': {
                            'Vitamin B12': {'pct': 45, 'amount': '1.1 mcg'},
                            'Niacin (B3)': {'pct': 55, 'amount': '11 mg'},
                            'Vitamin B6': {'pct': 35, 'amount': '0.42 mg'},
                            'Vitamin D': {'pct': 15, 'amount': '1.2 mcg'},
                            'Vitamin B2 (Riboflavin)': {'pct': 30, 'amount': '0.36 mg'},
                            'Folate (B9)': {'pct': 12, 'amount': '48 mcg'},
                        },
                        'minerals': {
                            'Selenium': {'pct': 60, 'amount': '42 mcg'},
                            'Phosphorus': {'pct': 40, 'amount': '480 mg'},
                            'Zinc': {'pct': 18, 'amount': '2.7 mg'},
                            'Iron': {'pct': 14, 'amount': '2.5 mg'},
                            'Potassium': {'pct': 22, 'amount': '770 mg'},
                            'Calcium': {'pct': 8, 'amount': '80 mg'},
                        },
                    },
                    {
                        'name': 'Tuna on Multigrain Toast + Avocado',
                        'emoji': '🐟',
                        'description': 'Canned tuna (in water) mixed with lemon, herbs on multigrain toast + half avocado.',
                        'serving': '2 toasts + toppings (320g)',
                        'calories': 410, 'protein': 32, 'carbs': 28, 'fat': 18, 'fiber': 7,
                        'best_for': ['Fat Loss', 'Endurance', 'Brain Health'],
                        'vitamins': {
                            'Vitamin D': {'pct': 35, 'amount': '2.8 mcg'},
                            'Vitamin B12': {'pct': 80, 'amount': '1.96 mcg'},
                            'Niacin (B3)': {'pct': 60, 'amount': '12 mg'},
                            'Vitamin B6': {'pct': 42, 'amount': '0.5 mg'},
                            'Vitamin E': {'pct': 15, 'amount': '2.25 mg'},
                            'Vitamin K': {'pct': 22, 'amount': '26.4 mcg'},
                        },
                        'minerals': {
                            'Selenium': {'pct': 85, 'amount': '59.5 mcg'},
                            'Potassium': {'pct': 30, 'amount': '1050 mg'},
                            'Phosphorus': {'pct': 35, 'amount': '420 mg'},
                            'Magnesium': {'pct': 20, 'amount': '80 mg'},
                            'Iron': {'pct': 14, 'amount': '2.5 mg'},
                            'Zinc': {'pct': 14, 'amount': '2.1 mg'},
                        },
                    },
                ],
            },
            {
                'meal_name': 'Mid-Morning Snack',
                'meal_time': '10:30 – 11:00 AM',
                'emoji': '🍎',
                'primary': {
                    'name': 'Hard Boiled Eggs + Apple',
                    'emoji': '🥚',
                    'description': '2 hard boiled eggs with a sprinkle of black pepper + 1 medium apple.',
                    'serving': '2 eggs + apple (250g)',
                    'calories': 230, 'protein': 14, 'carbs': 25, 'fat': 10, 'fiber': 4,
                    'best_for': ['Muscle Gain', 'Fat Loss'],
                    'vitamins': {
                        'Vitamin B12': {'pct': 36, 'amount': '0.9 mcg'},
                        'Vitamin D': {'pct': 14, 'amount': '1.1 mcg'},
                        'Vitamin B2 (Riboflavin)': {'pct': 26, 'amount': '0.31 mg'},
                        'Vitamin C': {'pct': 12, 'amount': '7.2 mg'},
                        'Vitamin A': {'pct': 15, 'amount': '120 mcg RAE'},
                        'Folate (B9)': {'pct': 12, 'amount': '48 mcg'},
                    },
                    'minerals': {
                        'Selenium': {'pct': 40, 'amount': '28 mcg'},
                        'Phosphorus': {'pct': 22, 'amount': '264 mg'},
                        'Iron': {'pct': 10, 'amount': '1.8 mg'},
                        'Zinc': {'pct': 10, 'amount': '1.5 mg'},
                        'Potassium': {'pct': 12, 'amount': '420 mg'},
                        'Calcium': {'pct': 6, 'amount': '60 mg'},
                    },
                },
                'alternatives': [
                    {
                        'name': 'Greek Yogurt + Chicken Salad',
                        'emoji': '🥗',
                        'description': 'Low-fat Greek yogurt (150g) + 50g shredded chicken with cucumber and herbs.',
                        'serving': '1 bowl (300g)',
                        'calories': 245, 'protein': 28, 'carbs': 12, 'fat': 8, 'fiber': 1,
                        'best_for': ['Muscle Gain', 'Fat Loss', 'Strength'],
                        'vitamins': {
                            'Vitamin B12': {'pct': 22, 'amount': '0.54 mcg'},
                            'Niacin (B3)': {'pct': 35, 'amount': '7 mg'},
                            'Vitamin B6': {'pct': 22, 'amount': '0.26 mg'},
                            'Vitamin B2 (Riboflavin)': {'pct': 28, 'amount': '0.34 mg'},
                            'Vitamin D': {'pct': 8, 'amount': '0.64 mcg'},
                            'Folate (B9)': {'pct': 6, 'amount': '24 mcg'},
                        },
                        'minerals': {
                            'Calcium': {'pct': 20, 'amount': '200 mg'},
                            'Phosphorus': {'pct': 28, 'amount': '336 mg'},
                            'Selenium': {'pct': 42, 'amount': '29.4 mcg'},
                            'Potassium': {'pct': 14, 'amount': '490 mg'},
                            'Zinc': {'pct': 12, 'amount': '1.8 mg'},
                            'Iron': {'pct': 6, 'amount': '1.1 mg'},
                        },
                    },
                    {
                        'name': 'Sardine Crackers with Cottage Cheese',
                        'emoji': '🐠',
                        'description': 'Whole grain crackers topped with sardines in olive oil and low-fat cottage cheese.',
                        'serving': '4 crackers + toppings (180g)',
                        'calories': 265, 'protein': 22, 'carbs': 20, 'fat': 10, 'fiber': 2,
                        'best_for': ['Endurance', 'Bone Health'],
                        'vitamins': {
                            'Vitamin B12': {'pct': 120, 'amount': '2.94 mcg'},
                            'Vitamin D': {'pct': 28, 'amount': '2.24 mcg'},
                            'Niacin (B3)': {'pct': 30, 'amount': '6 mg'},
                            'Vitamin B6': {'pct': 18, 'amount': '0.22 mg'},
                            'Vitamin E': {'pct': 10, 'amount': '1.5 mg'},
                            'Vitamin A': {'pct': 8, 'amount': '64 mcg RAE'},
                        },
                        'minerals': {
                            'Calcium': {'pct': 35, 'amount': '350 mg'},
                            'Selenium': {'pct': 75, 'amount': '52.5 mcg'},
                            'Phosphorus': {'pct': 40, 'amount': '480 mg'},
                            'Iron': {'pct': 15, 'amount': '2.7 mg'},
                            'Zinc': {'pct': 12, 'amount': '1.8 mg'},
                            'Potassium': {'pct': 14, 'amount': '490 mg'},
                        },
                    },
                ],
            },
            {
                'meal_name': 'Lunch',
                'meal_time': '1:00 – 2:00 PM',
                'emoji': '🌞',
                'primary': {
                    'name': 'Grilled Chicken Breast + Brown Rice + Salad',
                    'emoji': '🍗',
                    'description': '180g grilled skinless chicken breast with herbs, ¾ cup brown rice, large green salad with olive oil dressing.',
                    'serving': 'Full plate (550g)',
                    'calories': 580, 'protein': 48, 'carbs': 52, 'fat': 14, 'fiber': 6,
                    'best_for': ['Muscle Gain', 'Strength', 'Fat Loss'],
                    'vitamins': {
                        'Niacin (B3)': {'pct': 80, 'amount': '16 mg'},
                        'Vitamin B6': {'pct': 60, 'amount': '0.72 mg'},
                        'Vitamin B12': {'pct': 20, 'amount': '0.49 mcg'},
                        'Vitamin K': {'pct': 90, 'amount': '108 mcg'},
                        'Vitamin C': {'pct': 25, 'amount': '15 mg'},
                        'Folate (B9)': {'pct': 25, 'amount': '100 mcg'},
                    },
                    'minerals': {
                        'Selenium': {'pct': 70, 'amount': '49 mcg'},
                        'Phosphorus': {'pct': 50, 'amount': '600 mg'},
                        'Potassium': {'pct': 28, 'amount': '980 mg'},
                        'Magnesium': {'pct': 25, 'amount': '100 mg'},
                        'Zinc': {'pct': 25, 'amount': '3.75 mg'},
                        'Iron': {'pct': 20, 'amount': '3.6 mg'},
                    },
                },
                'alternatives': [
                    {
                        'name': 'Baked Salmon + Quinoa + Steamed Broccoli',
                        'emoji': '🐟',
                        'description': '160g baked Atlantic salmon fillet, ½ cup cooked quinoa, 1 cup steamed broccoli with lemon.',
                        'serving': 'Full plate (520g)',
                        'calories': 560, 'protein': 44, 'carbs': 40, 'fat': 22, 'fiber': 8,
                        'best_for': ['Endurance', 'Heart Health', 'Fat Loss'],
                        'vitamins': {
                            'Vitamin D': {'pct': 70, 'amount': '5.6 mcg'},
                            'Vitamin B12': {'pct': 150, 'amount': '3.68 mcg'},
                            'Vitamin C': {'pct': 90, 'amount': '54 mg'},
                            'Niacin (B3)': {'pct': 75, 'amount': '15 mg'},
                            'Vitamin K': {'pct': 140, 'amount': '168 mcg'},
                            'Vitamin B6': {'pct': 55, 'amount': '0.66 mg'},
                        },
                        'minerals': {
                            'Selenium': {'pct': 110, 'amount': '77 mcg'},
                            'Phosphorus': {'pct': 55, 'amount': '660 mg'},
                            'Potassium': {'pct': 35, 'amount': '1225 mg'},
                            'Magnesium': {'pct': 32, 'amount': '128 mg'},
                            'Iron': {'pct': 18, 'amount': '3.2 mg'},
                            'Zinc': {'pct': 20, 'amount': '3 mg'},
                        },
                    },
                    {
                        'name': 'Turkey Whole Wheat Wrap + Veggie Soup',
                        'emoji': '🌮',
                        'description': 'Whole wheat wrap with turkey slices, lettuce, tomato, hummus + 1 bowl vegetable soup.',
                        'serving': '1 wrap + soup (500g)',
                        'calories': 520, 'protein': 38, 'carbs': 55, 'fat': 14, 'fiber': 9,
                        'best_for': ['Muscle Gain', 'Fat Loss', 'General Fitness'],
                        'vitamins': {
                            'Niacin (B3)': {'pct': 65, 'amount': '13 mg'},
                            'Vitamin B6': {'pct': 45, 'amount': '0.54 mg'},
                            'Vitamin B12': {'pct': 25, 'amount': '0.61 mcg'},
                            'Vitamin A': {'pct': 40, 'amount': '320 mcg RAE'},
                            'Vitamin C': {'pct': 35, 'amount': '21 mg'},
                            'Folate (B9)': {'pct': 30, 'amount': '120 mcg'},
                        },
                        'minerals': {
                            'Selenium': {'pct': 55, 'amount': '38.5 mcg'},
                            'Phosphorus': {'pct': 42, 'amount': '504 mg'},
                            'Zinc': {'pct': 22, 'amount': '3.3 mg'},
                            'Potassium': {'pct': 28, 'amount': '980 mg'},
                            'Iron': {'pct': 22, 'amount': '4 mg'},
                            'Magnesium': {'pct': 22, 'amount': '88 mg'},
                        },
                    },
                ],
            },
            {
                'meal_name': 'Evening Snack',
                'meal_time': '4:30 – 5:00 PM',
                'emoji': '⚡',
                'primary': {
                    'name': 'Boiled Eggs + Roasted Peanuts',
                    'emoji': '🥜',
                    'description': '2 boiled eggs + 25g roasted peanuts + 1 banana. Ideal pre-workout fuel.',
                    'serving': 'Mix (250g)',
                    'calories': 320, 'protein': 18, 'carbs': 28, 'fat': 16, 'fiber': 3,
                    'best_for': ['Pre-workout', 'Muscle Gain'],
                    'vitamins': {
                        'Vitamin B12': {'pct': 36, 'amount': '0.9 mcg'},
                        'Niacin (B3)': {'pct': 25, 'amount': '5 mg'},
                        'Vitamin B6': {'pct': 22, 'amount': '0.26 mg'},
                        'Vitamin D': {'pct': 14, 'amount': '1.1 mcg'},
                        'Folate (B9)': {'pct': 16, 'amount': '64 mcg'},
                        'Vitamin E': {'pct': 12, 'amount': '1.8 mg'},
                    },
                    'minerals': {
                        'Selenium': {'pct': 45, 'amount': '31.5 mcg'},
                        'Magnesium': {'pct': 18, 'amount': '72 mg'},
                        'Phosphorus': {'pct': 28, 'amount': '336 mg'},
                        'Potassium': {'pct': 22, 'amount': '770 mg'},
                        'Zinc': {'pct': 14, 'amount': '2.1 mg'},
                        'Iron': {'pct': 12, 'amount': '2.2 mg'},
                    },
                },
                'alternatives': [
                    {
                        'name': 'Grilled Chicken Strips with Sauce',
                        'emoji': '🍖',
                        'description': '80g lean chicken strips marinated and grilled, with Greek yogurt dip.',
                        'serving': '1 serving (200g)',
                        'calories': 250, 'protein': 32, 'carbs': 8, 'fat': 10, 'fiber': 0,
                        'best_for': ['Muscle Gain', 'Strength', 'Pre-workout'],
                        'vitamins': {
                            'Niacin (B3)': {'pct': 55, 'amount': '11 mg'},
                            'Vitamin B6': {'pct': 40, 'amount': '0.48 mg'},
                            'Vitamin B12': {'pct': 18, 'amount': '0.44 mcg'},
                            'Vitamin B2 (Riboflavin)': {'pct': 18, 'amount': '0.22 mg'},
                            'Vitamin D': {'pct': 6, 'amount': '0.48 mcg'},
                            'Folate (B9)': {'pct': 4, 'amount': '16 mcg'},
                        },
                        'minerals': {
                            'Selenium': {'pct': 52, 'amount': '36.4 mcg'},
                            'Phosphorus': {'pct': 30, 'amount': '360 mg'},
                            'Potassium': {'pct': 18, 'amount': '630 mg'},
                            'Zinc': {'pct': 14, 'amount': '2.1 mg'},
                            'Iron': {'pct': 6, 'amount': '1.1 mg'},
                            'Calcium': {'pct': 12, 'amount': '120 mg'},
                        },
                    },
                    {
                        'name': 'Tuna Salad with Crackers',
                        'emoji': '🥗',
                        'description': 'Canned tuna with Greek yogurt mayo, celery and herbs, served with whole grain crackers.',
                        'serving': '1 bowl + crackers (230g)',
                        'calories': 290, 'protein': 28, 'carbs': 22, 'fat': 10, 'fiber': 2,
                        'best_for': ['Fat Loss', 'Muscle Gain'],
                        'vitamins': {
                            'Vitamin B12': {'pct': 90, 'amount': '2.2 mcg'},
                            'Vitamin D': {'pct': 25, 'amount': '2 mcg'},
                            'Niacin (B3)': {'pct': 55, 'amount': '11 mg'},
                            'Vitamin B6': {'pct': 35, 'amount': '0.42 mg'},
                            'Vitamin E': {'pct': 8, 'amount': '1.2 mg'},
                            'Vitamin B2 (Riboflavin)': {'pct': 12, 'amount': '0.14 mg'},
                        },
                        'minerals': {
                            'Selenium': {'pct': 100, 'amount': '70 mcg'},
                            'Phosphorus': {'pct': 32, 'amount': '384 mg'},
                            'Potassium': {'pct': 20, 'amount': '700 mg'},
                            'Magnesium': {'pct': 12, 'amount': '48 mg'},
                            'Iron': {'pct': 10, 'amount': '1.8 mg'},
                            'Zinc': {'pct': 10, 'amount': '1.5 mg'},
                        },
                    },
                ],
            },
            {
                'meal_name': 'Dinner',
                'meal_time': '7:30 – 9:00 PM',
                'emoji': '🌙',
                'primary': {
                    'name': 'Fish Curry + 2 Chapati + Salad',
                    'emoji': '🐡',
                    'description': 'Light tomato-coconut fish curry (Rohu/Tilapia 150g) + 2 whole wheat chapati + cucumber-carrot salad.',
                    'serving': 'Full meal (530g)',
                    'calories': 560, 'protein': 40, 'carbs': 58, 'fat': 16, 'fiber': 7,
                    'best_for': ['Muscle Gain', 'Heart Health', 'General Fitness'],
                    'vitamins': {
                        'Vitamin B12': {'pct': 65, 'amount': '1.59 mcg'},
                        'Vitamin D': {'pct': 30, 'amount': '2.4 mcg'},
                        'Niacin (B3)': {'pct': 55, 'amount': '11 mg'},
                        'Vitamin A': {'pct': 20, 'amount': '160 mcg RAE'},
                        'Vitamin C': {'pct': 18, 'amount': '10.8 mg'},
                        'Vitamin B6': {'pct': 45, 'amount': '0.54 mg'},
                    },
                    'minerals': {
                        'Selenium': {'pct': 80, 'amount': '56 mcg'},
                        'Phosphorus': {'pct': 48, 'amount': '576 mg'},
                        'Potassium': {'pct': 30, 'amount': '1050 mg'},
                        'Iron': {'pct': 22, 'amount': '4 mg'},
                        'Zinc': {'pct': 18, 'amount': '2.7 mg'},
                        'Magnesium': {'pct': 25, 'amount': '100 mg'},
                    },
                },
                'alternatives': [
                    {
                        'name': 'Chicken Stew + Sweet Potato Mash',
                        'emoji': '🍲',
                        'description': 'Lean chicken stew with carrots, peas, herbs in light broth + sweet potato mash.',
                        'serving': 'Full meal (520g)',
                        'calories': 530, 'protein': 42, 'carbs': 50, 'fat': 14, 'fiber': 8,
                        'best_for': ['Muscle Gain', 'Recovery', 'Strength'],
                        'vitamins': {
                            'Vitamin A': {'pct': 90, 'amount': '720 mcg RAE'},
                            'Niacin (B3)': {'pct': 70, 'amount': '14 mg'},
                            'Vitamin B6': {'pct': 55, 'amount': '0.66 mg'},
                            'Vitamin C': {'pct': 30, 'amount': '18 mg'},
                            'Vitamin B12': {'pct': 20, 'amount': '0.49 mcg'},
                            'Vitamin K': {'pct': 30, 'amount': '36 mcg'},
                        },
                        'minerals': {
                            'Potassium': {'pct': 40, 'amount': '1400 mg'},
                            'Selenium': {'pct': 65, 'amount': '45.5 mcg'},
                            'Phosphorus': {'pct': 45, 'amount': '540 mg'},
                            'Iron': {'pct': 18, 'amount': '3.2 mg'},
                            'Magnesium': {'pct': 22, 'amount': '88 mg'},
                            'Zinc': {'pct': 20, 'amount': '3 mg'},
                        },
                    },
                    {
                        'name': 'Mutton Soup + Brown Rice + Raita',
                        'emoji': '🍖',
                        'description': 'Clear mutton bone soup (high collagen, protein) + ¾ cup brown rice + cucumber raita.',
                        'serving': 'Full meal (550g)',
                        'calories': 580, 'protein': 38, 'carbs': 60, 'fat': 18, 'fiber': 5,
                        'best_for': ['Strength', 'Recovery', 'Muscle Gain'],
                        'vitamins': {
                            'Vitamin B12': {'pct': 55, 'amount': '1.35 mcg'},
                            'Niacin (B3)': {'pct': 45, 'amount': '9 mg'},
                            'Vitamin B6': {'pct': 30, 'amount': '0.36 mg'},
                            'Vitamin B2 (Riboflavin)': {'pct': 22, 'amount': '0.26 mg'},
                            'Zinc dependent B-Complex': {'pct': 20, 'amount': 'Multiple'},
                            'Folate (B9)': {'pct': 8, 'amount': '32 mcg'},
                        },
                        'minerals': {
                            'Iron': {'pct': 30, 'amount': '5.4 mg'},
                            'Zinc': {'pct': 35, 'amount': '5.25 mg'},
                            'Phosphorus': {'pct': 38, 'amount': '456 mg'},
                            'Selenium': {'pct': 45, 'amount': '31.5 mcg'},
                            'Potassium': {'pct': 25, 'amount': '875 mg'},
                            'Magnesium': {'pct': 20, 'amount': '80 mg'},
                        },
                    },
                ],
            },
        ],
    },
}

# Daily nutritional totals (approximate)
DAILY_TARGETS = {
    'calories': 2000,
    'protein': 150,
    'carbs': 250,
    'fat': 65,
    'fiber': 30,
}

NUTRIENT_INFO = {
    # Vitamins
    'Vitamin A': {'function': 'Eye health, immunity, skin', 'dv': '900 mcg RAE', 'icon': '👁️'},
    'Vitamin B1 (Thiamine)': {'function': 'Energy metabolism, nerve function', 'dv': '1.2 mg', 'icon': '⚡'},
    'Vitamin B2 (Riboflavin)': {'function': 'Energy production, cell growth', 'dv': '1.3 mg', 'icon': '🔋'},
    'Niacin (B3)': {'function': 'DNA repair, energy metabolism', 'dv': '16 mg', 'icon': '🧬'},
    'Vitamin B6': {'function': 'Protein metabolism, brain function', 'dv': '1.7 mg', 'icon': '🧠'},
    'Vitamin B12': {'function': 'Nerve health, red blood cells', 'dv': '2.4 mcg', 'icon': '🩸'},
    'Vitamin C': {'function': 'Antioxidant, collagen, immunity', 'dv': '90 mg', 'icon': '🍊'},
    'Vitamin D': {'function': 'Calcium absorption, bone health', 'dv': '20 mcg', 'icon': '☀️'},
    'Vitamin E': {'function': 'Antioxidant, immune function', 'dv': '15 mg', 'icon': '🛡️'},
    'Vitamin K': {'function': 'Blood clotting, bone metabolism', 'dv': '120 mcg', 'icon': '🦴'},
    'Folate (B9)': {'function': 'DNA synthesis, cell division', 'dv': '400 mcg', 'icon': '🔬'},
    # Minerals
    'Iron': {'function': 'Oxygen transport, energy', 'dv': '18 mg', 'icon': '💪'},
    'Calcium': {'function': 'Bone strength, muscle contraction', 'dv': '1000 mg', 'icon': '🦷'},
    'Magnesium': {'function': 'Muscle function, sleep, 300+ enzyme reactions', 'dv': '400 mg', 'icon': '😴'},
    'Zinc': {'function': 'Immunity, testosterone, wound healing', 'dv': '15 mg', 'icon': '🔰'},
    'Potassium': {'function': 'Blood pressure, muscle cramps', 'dv': '3500 mg', 'icon': '❤️'},
    'Phosphorus': {'function': 'Bone/teeth strength, energy ATP', 'dv': '1200 mg', 'icon': '🔋'},
    'Selenium': {'function': 'Antioxidant, thyroid, immunity', 'dv': '70 mcg', 'icon': '🛡️'},
    'Sodium': {'function': 'Fluid balance, nerve signals', 'dv': '2300 mg', 'icon': '💧'},
}


def generate_diet_from_ingredients(ingredients_str, diet_type='veg'):
    """
    Given a comma-separated string of ingredients, filters/synthesizes
    a complete 5-meal daily diet plan (Breakfast, Mid-Morning Snack, Lunch, Evening Snack, Dinner)
    incorporating those ingredients.
    """
    import random
    
    # 1. Parse and clean ingredients
    user_ingredients = [i.strip().lower() for i in ingredients_str.split(',') if i.strip()]
    if not user_ingredients:
        user_ingredients = ['vegetables']
        
    # Non-vegetarian keyword list
    non_veg_keywords = ['chicken', 'mutton', 'fish', 'egg', 'egg white', 'pork', 'beef', 'shrimp', 'salmon', 'tuna', 'turkey', 'prawns']
    
    # Filter ingredients if vegetarian
    if diet_type == 'veg':
        user_ingredients = [i for i in user_ingredients if not any(nv in i for nv in non_veg_keywords)]
        if not user_ingredients:
            user_ingredients = ['tofu', 'paneer', 'spinach', 'oats'] # fallback

    # 2. Setup standard meal periods and times
    periods_info = [
        ('Breakfast', '7:00 – 8:30 AM', '🥣', '☀️'),
        ('Mid-Morning Snack', '10:30 – 11:00 AM', '🍎', '🍎'),
        ('Lunch', '1:00 – 2:00 PM', '🍛', '🌞'),
        ('Evening Snack', '4:30 – 5:00 PM', '🧆', '⚡'),
        ('Dinner', '7:30 – 9:00 PM', '🥗', '🌙'),
    ]

    generated_meals = []
    used_ingredients = set()

    # Loop through each period and construct the meal
    for meal_name, meal_time, def_emoji, period_emoji in periods_info:
        matched_item = None
        is_custom = False
        
        # A. Look for matches in the existing database for this period
        db_meals = DIET_PLANS.get(diet_type, {}).get('meals', [])
        period_db_meals = [m for m in db_meals if m['meal_name'] == meal_name]
        
        if period_db_meals:
            db_meal = period_db_meals[0]
            # Check primary
            primary_name = db_meal['primary']['name'].lower()
            primary_desc = db_meal['primary']['description'].lower()
            for ing in user_ingredients:
                if ing in primary_name or ing in primary_desc:
                    matched_item = db_meal['primary']
                    used_ingredients.add(ing)
                    break
            
            # Check alternatives if primary didn't match
            if not matched_item:
                for alt in db_meal.get('alternatives', []):
                    alt_name = alt['name'].lower()
                    alt_desc = alt['description'].lower()
                    for ing in user_ingredients:
                        if ing in alt_name or ing in alt_desc:
                            matched_item = alt
                            used_ingredients.add(ing)
                            break
        
        # B. If no match in database, synthesize a custom meal using the ingredients!
        if not matched_item:
            is_custom = True
            # Choose 1 or 2 ingredients for this meal
            available_ings = [ing for ing in user_ingredients if ing not in used_ingredients]
            if not available_ings:
                available_ings = user_ingredients
            
            chosen_ings = random.sample(available_ings, min(2, len(available_ings)))
            for ci in chosen_ings:
                used_ingredients.add(ci)
            
            # Suffixes and naming patterns based on meal name
            if meal_name == 'Breakfast':
                suffixes = ['Oatmeal Bowl', 'Scramble', 'Platter', 'Smoothie Bowl', 'Pancakes']
                cals = random.randint(340, 390)
                prot = random.randint(12, 18)
                carbs = random.randint(45, 60)
                fat = random.randint(6, 12)
                fiber = random.randint(5, 8)
                emoji = '🥣'
            elif 'Snack' in meal_name:
                suffixes = ['Chaat', 'Bites', 'Mix', 'Shake', 'Salad']
                cals = random.randint(150, 195)
                prot = random.randint(4, 10)
                carbs = random.randint(15, 30)
                fat = random.randint(2, 6)
                fiber = random.randint(2, 5)
                emoji = '🍎'
            else: # Lunch or Dinner
                suffixes = ['Stir-Fry', 'Bowl', 'Rice Bowl', 'Platter', 'Wrap', 'Curry']
                cals = random.randint(480, 580)
                prot = random.randint(22, 34)
                carbs = random.randint(55, 75)
                fat = random.randint(10, 16)
                fiber = random.randint(6, 10)
                emoji = '🥗'
                
            # Customize protein boost if nonveg and has protein source
            has_meat = any(ci in ['chicken', 'mutton', 'fish', 'salmon', 'tuna', 'turkey'] for ci in chosen_ings)
            if has_meat and diet_type == 'nonveg':
                prot += 10
                fat += 3
                cals += 65
                emoji = '🍗'
            elif any(ci in ['egg', 'egg white'] for ci in chosen_ings):
                prot += 6
                cals += 40
                emoji = '🍳'
            elif any(ci in ['paneer', 'tofu', 'curd', 'yogurt'] for ci in chosen_ings):
                prot += 5
                cals += 30
                emoji = '🧀'
                
            ing_names_title = " & ".join([ci.title() for ci in chosen_ings])
            meal_suffix = random.choice(suffixes)
            recipe_name = f"Custom {ing_names_title} {meal_suffix}"
            
            recipe_description = (
                f"A freshly prepared, fitness-focused recipe using your ingredients: {', '.join(chosen_ings)}. "
                f"Sautéed with light olive oil, garnished with fresh herbs, and seasoned to taste for a balanced, nutritious profile."
            )
            
            # Synthesize vitamins & minerals
            vits = {
                'Vitamin C': {'pct': random.randint(15, 80), 'amount': f"{random.randint(10, 60)} mg"},
                'Folate (B9)': {'pct': random.randint(10, 40), 'amount': f"{random.randint(40, 160)} mcg"},
            }
            mins = {
                'Iron': {'pct': random.randint(8, 25), 'amount': f"{round(random.uniform(1.5, 4.5), 1)} mg"},
                'Calcium': {'pct': random.randint(10, 30), 'amount': f"{random.randint(100, 300)} mg"},
                'Potassium': {'pct': random.randint(10, 25), 'amount': f"{random.randint(350, 850)} mg"},
            }
            
            # Green veg boosts vitamins
            if any(ci in ['spinach', 'broccoli', 'kale', 'lettuce', 'cabbage', 'vegetables'] for ci in chosen_ings):
                vits['Vitamin A'] = {'pct': random.randint(40, 95), 'amount': f"{random.randint(300, 850)} mcg RAE"}
                vits['Vitamin K'] = {'pct': random.randint(80, 150), 'amount': f"{random.randint(96, 180)} mcg"}
            # Dairy/Meat boosts B12
            if has_meat or any(ci in ['milk', 'curd', 'yogurt', 'paneer', 'cheese'] for ci in chosen_ings):
                vits['Vitamin B12'] = {'pct': random.randint(15, 60), 'amount': f"{round(random.uniform(0.4, 1.8), 2)} mcg"}
                
            matched_item = {
                'name': recipe_name,
                'emoji': emoji,
                'description': recipe_description,
                'serving': '1 plate (approx. 350g)' if 'Snack' not in meal_name else '1 serving (150g)',
                'calories': cals, 'protein': prot, 'carbs': carbs, 'fat': fat, 'fiber': fiber,
                'best_for': ['Custom Plan'],
                'vitamins': vits,
                'minerals': mins,
                'is_custom': True,
                'ingredients_used': chosen_ings,
            }

        # Create structured meal representation
        generated_meals.append({
            'meal_name': meal_name,
            'meal_time': meal_time,
            'emoji': matched_item.get('emoji', def_emoji),
            'primary': matched_item,
            'alternatives': [], # no alternatives needed for custom query
            'is_custom': is_custom,
        })
        
    return {
        'meals': generated_meals,
        'used_ingredients': list(used_ingredients),
        'input_ingredients': user_ingredients,
    }
