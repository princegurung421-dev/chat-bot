import { useState } from 'react';
import { Day } from '@/lib/types';
import styles from './Itinerary.module.css';
import { MapPin, Clock, Mountain, Utensils, Bus, Bed, ChevronDown, ChevronUp } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

interface ItineraryProps {
    days: Day[];
}

export default function Itinerary({ days }: ItineraryProps) {
    const [expandedDay, setExpandedDay] = useState<number | null>(0);

    const toggleDay = (index: number) => {
        setExpandedDay(expandedDay === index ? null : index);
    };

    return (
        <div className={styles.container}>
            {days.map((day, index) => (
                <div key={index} className={styles.dayItem}>
                    <div className={styles.dot} />
                    <div className={styles.dayHeader} onClick={() => toggleDay(index)}>
                        <span className={styles.dayTitle}>Day {index + 1}</span>
                        {expandedDay === index ? <ChevronUp size={16} /> : <ChevronDown size={16} />}
                    </div>

                    <AnimatePresence>
                        {expandedDay === index && (
                            <motion.div
                                initial={{ height: 0, opacity: 0 }}
                                animate={{ height: 'auto', opacity: 1 }}
                                exit={{ height: 0, opacity: 0 }}
                                className={styles.details}
                            >
                                <p className="mb-2">{day.description}</p>

                                <div className={styles.metaGrid}>
                                    <div className={styles.metaItem}>
                                        <Clock size={14} className="text-secondary" />
                                        <span>{day.travelDuration}</span>
                                    </div>
                                    <div className={styles.metaItem}>
                                        <Mountain size={14} className="text-primary" />
                                        <span>{day.difficulty}</span>
                                    </div>
                                    <div className={styles.metaItem}>
                                        <Bed size={14} />
                                        <span>{day.accommodation}</span>
                                    </div>
                                    <div className={styles.metaItem}>
                                        <Utensils size={14} />
                                        <span>{day.foodService.join(", ")}</span>
                                    </div>
                                </div>

                                {day.locations.length > 0 && (
                                    <div className="mt-3 text-xs text-gray-400 flex gap-2 flex-wrap">
                                        <MapPin size={12} />
                                        {day.locations.map(l => l.displayName).join(" → ")}
                                    </div>
                                )}
                            </motion.div>
                        )}
                    </AnimatePresence>
                </div>
            ))}
        </div>
    );
}
